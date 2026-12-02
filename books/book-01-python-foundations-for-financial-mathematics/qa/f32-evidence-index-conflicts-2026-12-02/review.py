from copy import deepcopy
from pathlib import Path
import importlib.util, json, sys

here = Path(__file__).resolve().parent
repo = here.parents[3]
spec = importlib.util.spec_from_file_location("candidate", Path(sys.argv[1]))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
base = json.loads((here.parent / "f32-evidence-discovery-2026-12-02" / "index.json").read_text())
entry = {"producer_id": "f32-rerun-contract",
         "manifest_path": "books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-conflicts-2026-12-02/producer-rerun-manifest.json"}
before = deepcopy(base)
rows = []

def check(name, value):
    ok = bool(value); rows.append(ok); print("PASS" if ok else "FAIL", name)

def rejected(candidate, index=base):
    try: module.append_producer(index, candidate, repo)
    except ValueError: return True
    return False

updated = module.append_producer(base, entry, repo)
check("input index unchanged", base == before)
check("index schema preserved", updated.get("index_schema") == base.get("index_schema"))
check("one producer appended", len(updated.get("producers", [])) == 3)
check("existing order preserved", updated["producers"][:2] == base["producers"])
check("new producer last", updated["producers"][-1] == entry)
check("manifest paths unique", len({p["manifest_path"] for p in updated["producers"]}) == 3)
check("exact duplicate idempotent", module.append_producer(updated, entry, repo) == updated)
conflict = dict(entry, manifest_path=base["producers"][0]["manifest_path"])
check("producer id conflict rejected", rejected(conflict, updated))
same_revision = {"producer_id": "duplicate-revision", "manifest_path": entry["manifest_path"]}
check("duplicate revision rejected", rejected(same_revision, updated))
same_manifest = {"producer_id": "duplicate-manifest", "manifest_path": base["producers"][1]["manifest_path"]}
check("existing manifest revision rejected", rejected(same_manifest))
revisions = [json.loads((repo / p["manifest_path"]).read_text())["source_revision"] for p in updated["producers"]]
check("three source revisions unique", len(set(revisions)) == 3)
manifest = json.loads((repo / entry["manifest_path"]).read_text())
check("new acceptance remains pending", manifest["independent_review"] == manifest["approval"] == "pending")

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
