"""Discover and verify multiple Book 1 evidence producers."""
from pathlib import Path, PurePosixPath
import hashlib, json, re, sys

here = Path(__file__).resolve().parent
repo = here.parents[3]
schema = json.loads((here.parent / "f32-evidence-path-role-schema-2026-12-02" / "schema.json").read_text())
index = json.loads(Path(sys.argv[1]).read_text())
rows = []

def check(name, value):
    ok = bool(value)
    rows.append(ok)
    print("PASS" if ok else "FAIL", name)

entries = index.get("producers", [])
manifests = []
for entry in entries:
    p = repo / entry.get("manifest_path", "")
    manifests.append((entry, p, json.loads(p.read_text()) if p.is_file() else {}))

check("index schema version", index.get("index_schema") == "book-01-evidence-index-v1")
check("two producers discovered", len(entries) == 2)
check("producer ids distinct", len({e.get("producer_id") for e in entries}) == len(entries))
check("manifest paths distinct", len({e.get("manifest_path") for e in entries}) == len(entries))
check("manifest paths safe", all(not PurePosixPath(e.get("manifest_path", "/")).is_absolute() and ".." not in PurePosixPath(e.get("manifest_path", "")).parts for e in entries))
check("manifests exist", all(p.is_file() for _, p, _ in manifests))
check("schema ids match", all(m.get("artifact_schema", {}).get("schema_id") == schema["schema_id"] for _, _, m in manifests))
check("repository path bases", all(m.get("artifact_schema", {}).get("path_base") == "repository_root" for _, _, m in manifests))
check("full source revisions", all(re.fullmatch(r"[0-9a-f]{40}", m.get("source_revision", "")) for _, _, m in manifests))
expected_roles = set(schema["roles"])
check("roles complete per producer", all({a.get("role") for a in m.get("artifacts", [])} == expected_roles and len(m.get("artifacts", [])) == 4 for _, _, m in manifests))
artifacts = [(a, repo / a.get("path", "")) for _, _, m in manifests for a in m.get("artifacts", [])]
check("eight artifacts discovered", len(artifacts) == 8)
check("artifact paths unique", len({a.get("path") for a, _ in artifacts}) == len(artifacts))
check("artifact hashes match", all(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == a.get("sha256") for a, p in artifacts))
check("artifact sizes match", all(p.is_file() and p.stat().st_size == a.get("bytes") for a, p in artifacts))
check("acceptance remains pending", all(m.get("independent_review") == "pending" and m.get("approval") == "pending" for _, _, m in manifests))

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
