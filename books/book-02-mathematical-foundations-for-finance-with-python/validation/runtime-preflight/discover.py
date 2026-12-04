"""Read pinned Git objects, without executing discovered files."""
import ast, hashlib, json, subprocess, sys
from pathlib import Path
pin = subprocess.check_output(["git","rev-parse",sys.argv[1]+"^{commit}"],text=True).strip()
book = "books/book-02-mathematical-foundations-for-finance-with-python/"
fixture = book+"chapter-01/data/section-1.14-cases.json"
entries = []
imports = set()
local = set()
for line in subprocess.check_output(["git","ls-tree","-r",pin,"--",book],text=True).splitlines():
    meta,path = line.split("\t",1)
    if not path.endswith(".py") and path != fixture: continue
    sha = meta.split()[2]
    entries.append([path,sha])
    if not path.endswith(".py"): continue
    local.add(Path(path).stem)
    data = subprocess.check_output(["git","cat-file","blob",sha])
    for node in ast.walk(ast.parse(data)):
        names = ([a.name for a in node.names] if isinstance(node,ast.Import)
                 else [node.module or ""] if isinstance(node,ast.ImportFrom) else [])
        imports.update(n.split(".")[0] for n in names if n)
scripts=[p for p,_ in entries if Path(p).name.startswith(("check_","test_")) and p.endswith(".py")]
assert any(p==fixture for p,_ in entries)
print(json.dumps(dict(pin=pin, required=entries,python_count=len(entries)-1,scripts=scripts,
    static_external_candidates=sorted(imports-local-sys.stdlib_module_names),
    limits="Static imports only; dynamic imports, subprocesses, Git and non-Python runtime inputs require separate review."),indent=1))
