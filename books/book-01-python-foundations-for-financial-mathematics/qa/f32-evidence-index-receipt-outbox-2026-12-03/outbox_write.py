"""Durable pending receipt outbox and retry reconciliation for F32 checkpoints."""
from pathlib import Path
import hashlib, hmac, importlib.util, json, os


class OutboxAuthenticationError(ValueError):
    pass


def _receipt_module():
    path = Path(__file__).parent.parent / "f32-evidence-index-remote-receipt-2026-12-03" / "receipt_write.py"
    spec = importlib.util.spec_from_file_location("receipt_writer", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _anchor_module():
    path = Path(__file__).parent.parent / "f32-evidence-index-external-audit-anchor-2026-12-03" / "anchored_write.py"
    spec = importlib.util.spec_from_file_location("anchor_writer", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def _mac(key, value):
    return hmac.new(key, _canonical(value), hashlib.sha256).hexdigest()


def _seal(record, outbox_key):
    copy = dict(record); copy.pop("outbox_hmac_sha256", None)
    copy["outbox_hmac_sha256"] = _mac(outbox_key, copy)
    return copy


def _read_outbox(path, outbox_key):
    path = Path(path)
    if not path.exists():
        return {"outbox_schema": "book-01-receipt-outbox-v1", "records": []}
    journal = json.loads(path.read_text())
    if journal.get("outbox_schema") != "book-01-receipt-outbox-v1" or not isinstance(journal.get("records"), list):
        raise OutboxAuthenticationError("invalid outbox schema")
    for record in journal["records"]:
        copy = dict(record); supplied = copy.pop("outbox_hmac_sha256", None)
        if not isinstance(supplied, str) or not hmac.compare_digest(supplied, _mac(outbox_key, copy)):
            raise OutboxAuthenticationError("outbox authentication failed")
    return journal


def _write_outbox(path, journal):
    path = Path(path); temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(journal, indent=2, sort_keys=True) + "\n")
    with temporary.open("rb") as handle:
        os.fsync(handle.fileno())
    os.replace(temporary, path)


def _serialized(operation):
    from functools import wraps

    @wraps(operation)
    def locked(*args, **kwargs):
        import fcntl
        path = args[0] if args else kwargs[operation.__code__.co_varnames[0]]
        with open(str(path) + ".lock", "a+b") as handle:
            fcntl.flock(handle, fcntl.LOCK_EX)
            return operation(*args, **kwargs)
    return locked


@_serialized
def _enqueue(outbox_path, outbox_key, checkpoint):
    journal = _read_outbox(outbox_path, outbox_key)
    key = checkpoint["anchor_hmac_sha256"]
    for record in journal["records"]:
        if record["idempotency_key"] == key:
            if record["checkpoint"] != checkpoint:
                raise OutboxAuthenticationError("outbox idempotency conflict")
            return journal
    record = {"idempotency_key": key, "checkpoint": checkpoint,
              "state": "pending", "attempts": 0, "receipt": None}
    journal["records"].append(_seal(record, outbox_key)); _write_outbox(outbox_path, journal)
    return journal


@_serialized
def reconcile_outbox(outbox_path, outbox_key, receipt_sink, receipt_key):
    receipt_module = _receipt_module(); journal = _read_outbox(outbox_path, outbox_key)
    outcomes = {}  # Final journal states for records processed in this pass.
    failure_stages = {}
    first_failure = None
    for position, record in enumerate(journal["records"]):
        if record["state"] != "pending":
            continue
        record = dict(record); record.pop("outbox_hmac_sha256", None)
        limit = 3 + len(record.get("redrives", []))
        if record.get("reservations", record["attempts"]) >= limit:
            record.update(state="dead-letter", in_flight=False)
            journal["records"][position] = _seal(record, outbox_key)
            _write_outbox(outbox_path, journal)
            outcomes[record["idempotency_key"]] = record["state"]
            continue
        # A reservation is evidence of intent, not proof of a network call.
        record["reservations"] = record.get("reservations", record["attempts"]) + 1
        record["in_flight"] = True
        journal["records"][position] = _seal(record, outbox_key)
        _write_outbox(outbox_path, journal)
        record["attempts"] += 1
        record["in_flight"] = False
        stage = "publish"
        try:
            receipt = receipt_sink.publish(record["checkpoint"], record["idempotency_key"])
            stage = "verify"
            receipt_module._verify_receipt(receipt, record["checkpoint"], record["idempotency_key"], receipt_key)
        except Exception as exc:
            record.setdefault("failure_history", []).append({
                "reservation": record["reservations"], "stage": stage,
            })
            if record["reservations"] >= limit:
                record["state"] = "dead-letter"
            journal["records"][position] = _seal(record, outbox_key); _write_outbox(outbox_path, journal)
            outcomes[record["idempotency_key"]] = record["state"]
            failure_stages[record["idempotency_key"]] = stage
            if first_failure is None:
                first_failure = exc
            continue
        record["state"] = "accepted"; record["receipt"] = receipt
        journal["records"][position] = _seal(record, outbox_key); _write_outbox(outbox_path, journal)
        outcomes[record["idempotency_key"]] = record["state"]
    if first_failure is not None:
        error = receipt_module.RemoteReceiptError("outbox receipt reconciliation failed")
        error.outcomes = outcomes
        error.failure_stages = failure_stages
        raise error from first_failure
    return journal


def write_index(index_path, entry, repo_root, expected_sha256, owner_id, keyring,
                active_key_id, revoked_key_ids=(), timeout_seconds=1,
                transition_authorization=None, recovery_keys=None,
                authorization_time=None, *, anchor_path, anchor_key, outbox_path,
                outbox_key, receipt_sink, receipt_key,
                index_identity="book-01-f32-evidence-index"):
    result = _anchor_module().write_index(index_path, entry, repo_root, expected_sha256, owner_id,
                                          keyring, active_key_id, revoked_key_ids, timeout_seconds,
                                          transition_authorization, recovery_keys or {}, authorization_time,
                                          anchor_path=anchor_path, anchor_key=anchor_key,
                                          index_identity=index_identity)
    checkpoint = json.loads(Path(anchor_path).read_text())["events"][-1]
    _enqueue(outbox_path, outbox_key, checkpoint)
    journal = reconcile_outbox(outbox_path, outbox_key, receipt_sink, receipt_key)
    accepted = next(record for record in journal["records"] if record["idempotency_key"] == checkpoint["anchor_hmac_sha256"])
    return {"index_sha256": result, "receipt": accepted["receipt"]}


@_serialized
def redrive(path, key, identity, reason):
    """Authorize one more delivery attempt for a dead letter (single writer)."""
    journal = _read_outbox(path, key)
    for index, record in enumerate(journal["records"]):
        if record["idempotency_key"] == identity:
            if record["state"] != "dead-letter" or not isinstance(reason, str) or not reason.strip():
                raise ValueError("dead letter and nonempty reason required")
            record.setdefault("redrives", []).append({"after_attempt": record["attempts"], "reason": reason.strip()})
            record["state"] = "pending"
            journal["records"][index] = _seal(record, key)
            _write_outbox(path, journal)
            return
    raise ValueError("unknown identity")


@_serialized
def recover_receipt(path, outbox_key, identity, receipt, receipt_key):
    """Record authenticated acceptance for a dead letter without another delivery."""
    journal = _read_outbox(path, outbox_key)
    for i, record in enumerate(journal["records"]):
        if record["idempotency_key"] != identity:
            continue
        _receipt_module()._verify_receipt(receipt, record["checkpoint"], identity, receipt_key)
        if record["state"] == "accepted" and record["receipt"] == receipt:
            return
        if record["state"] != "dead-letter":
            raise ValueError("recovery requires a dead letter")
        record.update(state="accepted", receipt=dict(receipt), recovered_from_dead_letter=True)
        journal["records"][i] = _seal(record, outbox_key)
        _write_outbox(path, journal)
        return
    raise ValueError("unknown identity")
