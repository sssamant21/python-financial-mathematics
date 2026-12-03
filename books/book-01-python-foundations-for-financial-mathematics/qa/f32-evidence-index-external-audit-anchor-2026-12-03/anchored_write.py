"""Independent append-only audit-head anchoring for the supplemental F32 writer."""
from pathlib import Path
import hashlib, hmac, importlib.util, json, os


class AnchorAuthenticationError(ValueError):
    pass


class AnchorMismatchError(ValueError):
    pass


def _base():
    path = Path(__file__).parent.parent / "f32-evidence-index-authorization-validity-2026-12-03" / "validity_write.py"
    spec = importlib.util.spec_from_file_location("validity_writer", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def _mac(key, value):
    return hmac.new(key, _canonical(value), hashlib.sha256).hexdigest()


def _read_anchor(anchor_path, anchor_key):
    path = Path(anchor_path)
    if not path.exists():
        return {"anchor_schema": "book-01-audit-anchor-v1", "events": []}
    journal = json.loads(path.read_text())
    if journal.get("anchor_schema") != "book-01-audit-anchor-v1" or not isinstance(journal.get("events"), list):
        raise AnchorAuthenticationError("invalid anchor schema")
    previous = None
    for sequence, event in enumerate(journal["events"], 1):
        copy = dict(event); supplied = copy.pop("anchor_hmac_sha256", None)
        if (copy.get("sequence") != sequence or copy.get("previous_anchor_hmac_sha256") != previous or
                not isinstance(supplied, str) or not hmac.compare_digest(supplied, _mac(anchor_key, copy))):
            raise AnchorAuthenticationError("anchor authentication failed")
        previous = supplied
    return journal


def _audit_head(index_path):
    path = Path(index_path)
    audit = path.with_name("." + path.name + ".lock.audit.json")
    if not audit.exists():
        return None
    journal = json.loads(audit.read_text())
    events = journal.get("events", [])
    return events[-1].get("event_hmac_sha256") if events else journal.get("truncated_before_hmac_sha256")


def _verify_current_anchor(index_path, journal):
    if journal["events"] and journal["events"][-1].get("audit_head_hmac_sha256") != _audit_head(index_path):
        raise AnchorMismatchError("local audit head does not match external anchor")


def _append_anchor(anchor_path, journal, anchor_key, audit_head, index_identity):
    previous = journal["events"][-1]["anchor_hmac_sha256"] if journal["events"] else None
    event = {"sequence": len(journal["events"]) + 1,
             "index_identity": index_identity,
             "audit_head_hmac_sha256": audit_head,
             "previous_anchor_hmac_sha256": previous}
    event["anchor_hmac_sha256"] = _mac(anchor_key, event)
    journal["events"].append(event)
    path = Path(anchor_path); temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(journal, indent=2, sort_keys=True) + "\n")
    os.replace(temporary, path)


def write_index(index_path, entry, repo_root, expected_sha256, owner_id, keyring,
                active_key_id, revoked_key_ids=(), timeout_seconds=1,
                transition_authorization=None, recovery_keys=None,
                authorization_time=None, *, anchor_path, anchor_key,
                index_identity="book-01-f32-evidence-index"):
    if not isinstance(anchor_key, bytes) or len(anchor_key) < 16:
        raise ValueError("anchor key must contain at least 16 bytes")
    journal = _read_anchor(anchor_path, anchor_key)
    _verify_current_anchor(index_path, journal)
    result = _base().write_index(index_path, entry, repo_root, expected_sha256, owner_id,
                                 keyring, active_key_id, revoked_key_ids, timeout_seconds,
                                 transition_authorization, recovery_keys or {}, authorization_time)
    _append_anchor(anchor_path, journal, anchor_key, _audit_head(index_path), index_identity)
    return result
