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


def check(name, value):
    ok = bool(value)
    rows.append(ok)
    print("PASS" if ok else "FAIL", name)


with tempfile.TemporaryDirectory() as temp:
    path = Path(temp) / "index.json"
    original = source.read_bytes()
    path.write_bytes(original)
    digest = hashlib.sha256(original).hexdigest()
    abandoned = path.with_name(".index.json.crashed.tmp")
    abandoned.write_text("partial")
    unrelated = path.with_name(".other.tmp")
    unrelated.write_text("keep")
    returned = module.write_index(path, entry, repo, digest, "owner-one", 1)
    updated = path.read_bytes()
    lock_path = path.with_name(".index.json.lock")
    first = json.loads(lock_path.read_text())
    check("append digest returned", returned == hashlib.sha256(updated).hexdigest())
    check("producer appended", len(json.loads(updated)["producers"]) == 3)
    check("abandoned writer temp removed", not abandoned.exists())
    check("unrelated temp preserved", unrelated.read_text() == "keep")
    check("lock schema recorded", first.get("lock_schema") == "book-01-evidence-lock-v1")
    check("positive fencing token", isinstance(first.get("fencing_token"), int) and first["fencing_token"] > 0)
    check("first attempt released", first.get("state") == "released")
    check("first owner recorded", first.get("owner_id") == "owner-one")
    returned_again = module.write_index(path, entry, repo, hashlib.sha256(updated).hexdigest(), "owner-two", 1)
    second = json.loads(lock_path.read_text())
    check("exact duplicate byte-idempotent", returned_again == hashlib.sha256(updated).hexdigest() and path.read_bytes() == updated)
    check("duplicate attempt advances token", isinstance(second.get("fencing_token"), int) and isinstance(first.get("fencing_token"), int) and second["fencing_token"] == first["fencing_token"] + 1)
    try:
        module.write_index(path, entry, repo, digest, "stale-owner", 1)
    except Exception as exc:
        stale = exc.__class__.__name__ == "StaleBaseError"
    else:
        stale = False
    third = json.loads(lock_path.read_text())
    check("stale base rejected", stale)
    check("failed attempt releases lock", third.get("state") == "released")
    check("failed attempt advances token", isinstance(third.get("fencing_token"), int) and isinstance(second.get("fencing_token"), int) and third["fencing_token"] == second["fencing_token"] + 1)
    check("stable lock path", lock_path.name == ".index.json.lock")
    check("source index never mutated", source.read_bytes() == original)

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
