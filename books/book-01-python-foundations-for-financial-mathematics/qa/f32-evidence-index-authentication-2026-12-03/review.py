from pathlib import Path
import hashlib
import hmac
import importlib.util
import inspect
import json
import sys
import tempfile

here = Path(__file__).resolve().parent
repo = here.parents[3]
spec = importlib.util.spec_from_file_location("candidate", Path(sys.argv[1]))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
key = b"candidate-validation-key-01"
wrong_key = b"candidate-validation-key-02"
key_id = "qa-key-01"
source = here.parent / "f32-evidence-discovery-2026-12-02" / "index.json"
entry = {"producer_id": "f32-rerun-contract", "manifest_path": "books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-conflicts-2026-12-02/producer-rerun-manifest.json"}
keyed = "auth_key" in inspect.signature(module.write_index).parameters
rows = []


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def mac(secret, value):
    return hmac.new(secret, canonical(value), hashlib.sha256).hexdigest()


def write(path, expected, owner, secret=key, identity=key_id):
    if keyed:
        return module.write_index(path, entry, repo, expected, owner, secret, identity, 1)
    return module.write_index(path, entry, repo, expected, owner, 1)


def check(name, value):
    ok = bool(value)
    rows.append(ok)
    print("PASS" if ok else "FAIL", name)


with tempfile.TemporaryDirectory() as temp:
    path = Path(temp) / "index.json"
    original = source.read_bytes()
    path.write_bytes(original)
    returned = write(path, hashlib.sha256(original).hexdigest(), "owner-1")
    updated = path.read_bytes()
    current = hashlib.sha256(updated).hexdigest()
    lock_path = path.with_name(".index.json.lock")
    audit_path = path.with_name(".index.json.lock.audit.json")
    write(path, current, "owner-2")
    try:
        write(path, hashlib.sha256(original).hexdigest(), "owner-3")
    except Exception as exc:
        stale = exc.__class__.__name__ == "StaleBaseError"
    else:
        stale = False
    for number in range(4, 7):
        write(path, current, f"owner-{number}")
    metadata = json.loads(lock_path.read_text())
    supplied = metadata.pop("metadata_hmac_sha256", None)
    metadata_mac_valid = isinstance(supplied, str) and hmac.compare_digest(supplied, mac(key, metadata))
    metadata["metadata_hmac_sha256"] = supplied
    journal = json.loads(audit_path.read_text()) if audit_path.exists() else {}
    events = journal.get("events", [])
    previous = journal.get("truncated_before_hmac_sha256")
    chain_valid = True
    for event in events:
        copy = dict(event)
        supplied_event = copy.pop("event_hmac_sha256", None)
        chain_valid = chain_valid and copy.get("previous_event_hmac_sha256") == previous and isinstance(supplied_event, str) and hmac.compare_digest(supplied_event, mac(key, copy))
        previous = supplied_event
    serialized = lock_path.read_bytes() + (audit_path.read_bytes() if audit_path.exists() else b"")
    check("append digest returned", returned == current)
    check("v3 metadata schema", metadata.get("lock_schema") == "book-01-evidence-lock-v3")
    check("HMAC algorithm recorded", metadata.get("auth_algorithm") == "HMAC-SHA256")
    check("key identity recorded", metadata.get("key_id") == key_id)
    check("metadata HMAC valid", metadata_mac_valid)
    check("key material absent", key not in serialized and wrong_key not in serialized)
    check("positive token and released", isinstance(metadata.get("fencing_token"), int) and metadata["fencing_token"] > 0 and metadata.get("state") == "released")
    check("authenticated audit schema", journal.get("audit_schema") == "book-01-evidence-lock-audit-v2")
    check("audit bounded", len(events) == 4)
    check("authenticated truncation anchor", isinstance(journal.get("truncated_before_hmac_sha256"), str))
    check("audit HMAC chain valid", chain_valid)
    check("stale failure retained", stale and any(event.get("outcome") == "error:StaleBaseError" for event in events))
    before_wrong = path.read_bytes()
    try:
        write(path, current, "wrong-key-owner", wrong_key, key_id)
    except Exception as exc:
        wrong_rejected = exc.__class__.__name__ == "LockAuthenticationError"
    else:
        wrong_rejected = False
    check("wrong key rejected", wrong_rejected)
    check("wrong key preserves index", path.read_bytes() == before_wrong)
    try:
        write(path, current, "wrong-id-owner", key, "qa-key-02")
    except Exception as exc:
        identity_rejected = exc.__class__.__name__ == "LockAuthenticationError"
    else:
        identity_rejected = False
    check("wrong key identity rejected", identity_rejected)
    tampered = json.loads(lock_path.read_text())
    tampered["owner_id"] = "altered-owner"
    lock_path.write_text(json.dumps(tampered) + "\n")
    try:
        write(path, current, "owner-7")
    except Exception as exc:
        tamper_rejected = exc.__class__.__name__ in {"LockAuthenticationError", "LockMetadataError"}
    else:
        tamper_rejected = False
    check("tampered ownership rejected", tamper_rejected)
    check("tamper preserves index", path.read_bytes() == before_wrong)
    check("source index never mutated", source.read_bytes() == original)

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
