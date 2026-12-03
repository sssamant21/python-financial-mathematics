from pathlib import Path
import gzip
import json
import subprocess

here = Path(__file__).resolve().parent
root = here.parents[3]
record = json.loads(gzip.decompress((here / "runtime.json.gz").read_bytes()))
pin = record["executable_source_revision"]
prefix = "books/book-02-mathematical-foundations-for-finance-with-python/"
fixture = prefix + "chapter-01/data/section-1.14-cases.json"
entries = {}
for line in subprocess.check_output(["git", "ls-tree", "-r", pin, "--", prefix], cwd=root, text=True).splitlines():
    meta, path = line.split("\t", 1)
    if path.endswith(".py") or path == fixture:
        entries[path] = meta.split()[2]
recorded = {row["path"]: row["sha"] for row in record["manifest"]}
assert len(recorded) == len(record["manifest"]) and recorded == entries
python_paths = {path for path in entries if path.endswith(".py")}
scripts = {path for path in python_paths if Path(path).name.startswith(("check_", "test_"))}
assert len(record["compiled"]) == len(python_paths) and {row["path"] for row in record["compiled"]} == python_paths
assert len(record["scripts"]) == len(scripts) and {row["path"] for row in record["scripts"]} == scripts
assert record["assertions_enabled"] and record["hashes_verified_before"] and record["hashes_verified_after"]
assert all(row["passed"] for row in record["compiled"] + record["scripts"])
result = {"pin": pin, "required_blobs": len(entries), "compiled": len(python_paths),
          "compiled_passed": sum(row["passed"] for row in record["compiled"]),
          "scripts": len(scripts), "scripts_passed": sum(row["passed"] for row in record["scripts"]),
          "exact_path_sets": True, "manifest_matches_pinned_tree": True,
          "source_fixture_hashes_verified_before_after": True, "seconds": record["seconds"],
          "limits": "Candidate Linux execution only; COV38 categories remain partial, none closed; no reviewer/platform/model/release/canonical acceptance"}
(here / "verification.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))
