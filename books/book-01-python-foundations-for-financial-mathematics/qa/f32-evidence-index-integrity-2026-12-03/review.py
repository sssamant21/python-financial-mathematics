from pathlib import Path
import hashlib
import importlib.util
import json
import sys
import tempfile

here = Path(__file__).resolve().parent
repo = here.parents[3]
spec = importlib.util.spec_from_file_location("candidate", Path(sys.argv[1]))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
source = here.parent / "f32-evidence-discovery-2026-12-02" / "index.json"
entry = {"producer_id": "f32-rerun-contract", "manifest_path": "books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-conflicts-2026-12-02/producer-rerun-manifest.json"}
rows = []


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def check(name, value):
    ok = bool(value)
    rows.append(ok)
    print("PASS" if ok else "FAIL", name)


with tempfile.TemporaryDirectory() as temp:
    path = Path(temp) / "index.json"
    original = source.read_bytes()
    path.write_bytes(original)
    original_digest = hashlib.sha256(original).hexdigest()
    returned = module.write_index(path, entry, repo, original_digest, "owner-1", 1)
    updated = path.read_bytes()
    current_digest = hashlib.sha256(updated).hexdigest()
    lock_path = path.with_name(".index.json.lock")
    audit_path = path.with_name(".index.json.lock.audit.json")
    module.write_index(path, entry, repo, current_digest, "owner-2", 1)
    try:
        module.write_index(path, entry, repo, original_digest, "owner-3", 1)
    except Exception as exc:
        stale = exc.__class__.__name__ == "StaleBaseError"
    else:
        stale = False
    for number in range(4, 7):
        module.write_index(path, entry, repo, current_digest, f"owner-{number}", 1)
    metadata = json.loads(lock_path.read_text())
    seal = metadata.pop("integrity_sha256", None)
    seal_valid = seal == digest(metadata)
    metadata["integrity_sha256"] = seal
    journal = json.loads(audit_path.read_text()) if audit_path.exists() else {}
    events = journal.get("events", [])
    previous = journal.get("truncated_before_sha256")
    chain_valid = True
    for event in events:
        event_copy = dict(event)
        event_seal = event_copy.pop("event_sha256", None)
        chain_valid = chain_valid and event_copy.get("previous_event_sha256") == previous and event_seal == digest(event_copy)
        previous = event_seal
    check("append digest returned", returned == current_digest)
    check("producer appended", len(json.loads(updated)["producers"]) == 3)
    check("v2 metadata schema", metadata.get("lock_schema") == "book-01-evidence-lock-v2")
    check("metadata seal valid", seal_valid)
    check("positive fencing token", isinstance(metadata.get("fencing_token"), int) and metadata["fencing_token"] > 0)
    check("latest attempt released", metadata.get("state") == "released")
    check("audit schema", journal.get("audit_schema") == "book-01-evidence-lock-audit-v1")
    check("audit bounded to four", len(events) == 4)
    check("audit truncation anchor", isinstance(journal.get("truncated_before_sha256"), str))
    check("audit hash chain valid", chain_valid)
    check("stale failure retained", any(event.get("outcome") == "error:StaleBaseError" for event in events))
    check("retained tokens monotonic", [event.get("fencing_token") for event in events] == sorted(event.get("fencing_token") for event in events))
    check("duplicate attempts preserve bytes", path.read_bytes() == updated)
    check("stale base rejected", stale)
    before_tamper = path.read_bytes()
    tampered = json.loads(lock_path.read_text())
    tampered["owner_id"] = "altered-owner"
    lock_path.write_text(json.dumps(tampered) + "\n")
    try:
        module.write_index(path, entry, repo, current_digest, "owner-7", 1)
    except Exception as exc:
        tamper_rejected = exc.__class__.__name__ == "LockMetadataError"
    else:
        tamper_rejected = False
    check("tampered metadata rejected", tamper_rejected)
    check("tamper rejection preserves index", path.read_bytes() == before_tamper)
    check("stable lock and audit paths", lock_path.name == ".index.json.lock" and audit_path.name == ".index.json.lock.audit.json")
    check("source index never mutated", source.read_bytes() == original)

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
