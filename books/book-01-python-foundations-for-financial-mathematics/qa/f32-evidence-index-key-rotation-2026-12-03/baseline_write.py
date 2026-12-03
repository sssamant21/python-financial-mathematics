"""Keyed ownership metadata and bounded authenticated audit for the supplemental index."""
from contextlib import contextmanager
from pathlib import Path
import fcntl
import hashlib
import hmac
import importlib.util
import json
import os
import time


class LockAuthenticationError(ValueError):
    pass


def _writer(repo_root):
    path = Path(repo_root) / "books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-atomic-write-2026-12-03/atomic_write.py"
    spec = importlib.util.spec_from_file_location("atomic_writer", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def _mac(key, value):
    return hmac.new(key, _canonical(value), hashlib.sha256).hexdigest()


def _metadata(handle, key, key_id):
    handle.seek(0)
    raw = handle.read()
    if not raw:
        return {}
    try:
        value = json.loads(raw.decode())
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise LockAuthenticationError("invalid lock metadata") from exc
    supplied = value.pop("metadata_hmac_sha256", None)
    if value.get("key_id") != key_id or not isinstance(supplied, str) or not hmac.compare_digest(supplied, _mac(key, value)):
        raise LockAuthenticationError("lock metadata authentication failed")
    value["metadata_hmac_sha256"] = supplied
    return value


def _record(handle, owner_id, token, state, key, key_id):
    value = {"lock_schema": "book-01-evidence-lock-v3", "auth_algorithm": "HMAC-SHA256",
             "key_id": key_id, "owner_id": owner_id, "pid": os.getpid(),
             "fencing_token": token, "state": state}
    value["metadata_hmac_sha256"] = _mac(key, value)
    handle.seek(0)
    handle.truncate()
    handle.write((json.dumps(value, sort_keys=True) + "\n").encode())
    handle.flush()
    os.fsync(handle.fileno())


def _audit_path(index_path):
    path = Path(index_path)
    return path.with_name("." + path.name + ".lock.audit.json")


def _append_audit(index_path, token, owner_id, outcome, key, key_id, maximum=4):
    path = _audit_path(index_path)
    if path.exists():
        journal = json.loads(path.read_text())
    else:
        journal = {"audit_schema": "book-01-evidence-lock-audit-v2", "auth_algorithm": "HMAC-SHA256",
                   "key_id": key_id, "truncated_before_hmac_sha256": None, "events": []}
    if journal.get("key_id") != key_id:
        raise LockAuthenticationError("audit key identity mismatch")
    previous = journal["events"][-1]["event_hmac_sha256"] if journal["events"] else journal["truncated_before_hmac_sha256"]
    event = {"fencing_token": token, "owner_id": owner_id, "outcome": outcome,
             "previous_event_hmac_sha256": previous, "key_id": key_id}
    event["event_hmac_sha256"] = _mac(key, event)
    journal["events"].append(event)
    if len(journal["events"]) > maximum:
        dropped = journal["events"][:-maximum]
        journal["truncated_before_hmac_sha256"] = dropped[-1]["event_hmac_sha256"]
        journal["events"] = journal["events"][-maximum:]
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(journal, indent=2, sort_keys=True) + "\n")
    os.replace(temporary, path)


@contextmanager
def index_lock(index_path, owner_id, auth_key, key_id, timeout_seconds=1):
    path = Path(index_path)
    lock = path.with_name("." + path.name + ".lock")
    handle = lock.open("a+b")
    deadline = time.monotonic() + timeout_seconds
    token = None
    outcome = "released"
    try:
        while True:
            try:
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise TimeoutError("evidence index lock is held")
                time.sleep(.01)
        previous = _metadata(handle, auth_key, key_id).get("fencing_token", 0)
        token = previous + 1 if isinstance(previous, int) and previous >= 0 else 1
        _record(handle, owner_id, token, "held", auth_key, key_id)
        try:
            yield lock, token
        except BaseException as exc:
            outcome = "error:" + exc.__class__.__name__
            raise
        finally:
            _record(handle, owner_id, token, "released", auth_key, key_id)
            _append_audit(path, token, owner_id, outcome, auth_key, key_id)
    finally:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        finally:
            handle.close()


def _remove_abandoned(index_path):
    path = Path(index_path)
    for candidate in path.parent.glob(f".{path.name}.*.tmp"):
        if candidate.is_file() or candidate.is_symlink():
            candidate.unlink()


def write_index(index_path, entry, repo_root, expected_sha256, owner_id, auth_key, key_id, timeout_seconds=1):
    if not isinstance(auth_key, bytes) or len(auth_key) < 16:
        raise ValueError("auth_key must contain at least 16 bytes")
    if not isinstance(key_id, str) or not key_id:
        raise ValueError("key_id is required")
    with index_lock(index_path, owner_id, auth_key, key_id, timeout_seconds):
        _remove_abandoned(index_path)
        return _writer(repo_root).write_index(index_path, entry, repo_root, expected_sha256)
