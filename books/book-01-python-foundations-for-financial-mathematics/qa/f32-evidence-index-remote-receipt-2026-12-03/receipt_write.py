"""Authenticated idempotent receipt boundary for an external audit-anchor sink."""
from pathlib import Path
import hashlib, hmac, importlib.util, json


class RemoteReceiptError(ValueError):
    pass


def _base():
    path = Path(__file__).parent.parent / "f32-evidence-index-external-audit-anchor-2026-12-03" / "anchored_write.py"
    spec = importlib.util.spec_from_file_location("anchor_writer", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def _digest(value):
    return hashlib.sha256(_canonical(value)).hexdigest()


def _mac(key, value):
    return hmac.new(key, _canonical(value), hashlib.sha256).hexdigest()


class InMemoryReceiptSink:
    """Deterministic test double for a remote idempotent receipt service."""
    def __init__(self, receipt_key):
        if not isinstance(receipt_key, bytes) or len(receipt_key) < 16:
            raise ValueError("receipt key must contain at least 16 bytes")
        self.receipt_key = receipt_key
        self.receipts = {}

    def publish(self, checkpoint, idempotency_key):
        checkpoint_digest = _digest(checkpoint)
        if idempotency_key in self.receipts:
            receipt = self.receipts[idempotency_key]
            if receipt["checkpoint_sha256"] != checkpoint_digest:
                raise RemoteReceiptError("idempotency key conflicts with another checkpoint")
            return dict(receipt)
        core = {"receipt_schema": "book-01-anchor-receipt-v1",
                "receipt_id": hashlib.sha256(idempotency_key.encode()).hexdigest()[:24],
                "idempotency_key": idempotency_key,
                "checkpoint_sha256": checkpoint_digest,
                "status": "accepted"}
        core["receipt_hmac_sha256"] = _mac(self.receipt_key, core)
        self.receipts[idempotency_key] = dict(core)
        return dict(core)


def _last_checkpoint(anchor_path):
    journal = json.loads(Path(anchor_path).read_text())
    events = journal.get("events", [])
    if not events:
        raise RemoteReceiptError("anchor checkpoint missing")
    return events[-1]


def _verify_receipt(receipt, checkpoint, idempotency_key, receipt_key):
    if not isinstance(receipt, dict):
        raise RemoteReceiptError("receipt must be a mapping")
    copy = dict(receipt); supplied = copy.pop("receipt_hmac_sha256", None)
    if (copy.get("receipt_schema") != "book-01-anchor-receipt-v1" or
            copy.get("idempotency_key") != idempotency_key or
            copy.get("checkpoint_sha256") != _digest(checkpoint) or
            copy.get("status") != "accepted" or not isinstance(supplied, str) or
            not hmac.compare_digest(supplied, _mac(receipt_key, copy))):
        raise RemoteReceiptError("remote receipt authentication failed")
    return True


def write_index(index_path, entry, repo_root, expected_sha256, owner_id, keyring,
                active_key_id, revoked_key_ids=(), timeout_seconds=1,
                transition_authorization=None, recovery_keys=None,
                authorization_time=None, *, anchor_path, anchor_key,
                receipt_sink, receipt_key, index_identity="book-01-f32-evidence-index"):
    result = _base().write_index(index_path, entry, repo_root, expected_sha256, owner_id,
                                 keyring, active_key_id, revoked_key_ids, timeout_seconds,
                                 transition_authorization, recovery_keys or {}, authorization_time,
                                 anchor_path=anchor_path, anchor_key=anchor_key,
                                 index_identity=index_identity)
    checkpoint = _last_checkpoint(anchor_path)
    idempotency_key = checkpoint["anchor_hmac_sha256"]
    try:
        receipt = receipt_sink.publish(checkpoint, idempotency_key)
    except Exception as exc:
        if isinstance(exc, RemoteReceiptError):
            raise
        raise RemoteReceiptError("remote receipt publication failed after local checkpoint") from exc
    _verify_receipt(receipt, checkpoint, idempotency_key, receipt_key)
    return {"index_sha256": result, "receipt": receipt}
