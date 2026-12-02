"""Validate the shared Book 1 evidence artifact path/role schema."""
from pathlib import Path, PurePosixPath
import hashlib, json, re, sys

here = Path(__file__).resolve().parent
repo = here.parents[3]
schema = json.loads((here / "schema.json").read_text())
candidate = json.loads(Path(sys.argv[1]).read_text())
rows = []

def check(name, value):
    ok = bool(value)
    rows.append(ok)
    print("PASS" if ok else "FAIL", name)

artifacts = candidate.get("artifacts", [])
declared = candidate.get("artifact_schema", {})
roles = {item.get("role") for item in artifacts}
paths = [item.get("path") for item in artifacts]
expected_roles = set(schema["roles"])

check("full source revision", re.fullmatch(r"[0-9a-f]{40}", candidate.get("source_revision", "")))
check("schema identifier", declared.get("schema_id") == schema["schema_id"])
check("repository path base", declared.get("path_base") == schema["path_base"])
check("POSIX relative syntax", declared.get("path_syntax") == schema["path_syntax"])
check("four required roles", roles == expected_roles and len(artifacts) == 4)
check("roles registered", all(role in schema["roles"] for role in roles))
check("unique artifact paths", len(paths) == len(set(paths)) == 4)
check("safe relative paths", all(isinstance(p, str) and not PurePosixPath(p).is_absolute() and ".." not in PurePosixPath(p).parts for p in paths))
check("Book 1 QA paths", all(isinstance(p, str) and p.startswith("books/book-01-python-foundations-for-financial-mathematics/qa/") for p in paths))

resolved = [(repo / p) if isinstance(p, str) else repo for p in paths]
check("artifacts exist", all(p.is_file() for p in resolved))
check("hashes match", len(resolved) == len(artifacts) and all(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == item.get("sha256") for p, item in zip(resolved, artifacts)))
check("sizes match", len(resolved) == len(artifacts) and all(p.is_file() and p.stat().st_size == item.get("bytes") for p, item in zip(resolved, artifacts)))
link = candidate.get("correction_link", {})
check("correction run ids distinct", bool(link.get("initial")) and bool(link.get("corrected")) and link["initial"] != link["corrected"])
check("acceptance states remain separate", candidate.get("independent_review") == "pending" and candidate.get("approval") == "pending" and not ({"independent_review", "approval"} & roles))

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
