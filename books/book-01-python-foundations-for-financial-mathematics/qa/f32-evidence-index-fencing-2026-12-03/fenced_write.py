"""Fenced, process-serialized wrapper for the supplemental evidence-index writer."""
from contextlib import contextmanager
from pathlib import Path
import fcntl
import importlib.util
import json
import os
import time


def _writer(repo_root):
    path = Path(repo_root) / "books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-atomic-write-2026-12-03/atomic_write.py"
    spec = importlib.util.spec_from_file_location("atomic_writer", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _metadata(handle):
    handle.seek(0)
    try:
        value = json.loads(handle.read().decode())
    except (UnicodeDecodeError, json.JSONDecodeError):
        return {}
    return value if isinstance(value, dict) else {}


def _record(handle, owner_id, token, state):
    value = {"lock_schema": "book-01-evidence-lock-v1", "owner_id": owner_id,
             "pid": os.getpid(), "fencing_token": token, "state": state}
    handle.seek(0)
    handle.truncate()
    handle.write((json.dumps(value, sort_keys=True) + "\n").encode())
    handle.flush()
    os.fsync(handle.fileno())


@contextmanager
def index_lock(index_path, owner_id, timeout_seconds=1):
    lock = Path(index_path).with_name("." + Path(index_path).name + ".lock")
    handle = lock.open("a+b")
    deadline = time.monotonic() + timeout_seconds
    try:
        while True:
            try:
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise TimeoutError("evidence index lock is held")
                time.sleep(.01)
        previous = _metadata(handle).get("fencing_token", 0)
        token = previous + 1 if isinstance(previous, int) and previous >= 0 else 1
        _record(handle, owner_id, token, "held")
        try:
            yield lock, token
        finally:
            _record(handle, owner_id, token, "released")
    finally:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        finally:
            handle.close()


def _remove_abandoned(index_path):
    path = Path(index_path)
    removed = []
    for candidate in path.parent.glob(f".{path.name}.*.tmp"):
        if candidate.is_file() or candidate.is_symlink():
            candidate.unlink()
            removed.append(candidate.name)
    return sorted(removed)


def write_index(index_path, entry, repo_root, expected_sha256, owner_id, timeout_seconds=1):
    with index_lock(index_path, owner_id, timeout_seconds):
        _remove_abandoned(index_path)
        return _writer(repo_root).write_index(index_path, entry, repo_root, expected_sha256)
