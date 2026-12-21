"""Run exact-source Book 1 native unittest listings from a pinned Git worktree.

Usage: python run_reference_regression.py REPO REV NEW_OUTPUT_DIR
Run only Chapters 3, 4, 6–21. Chapter 5 has separate package/workflow prerequisites.
No install or network requests; all extracted modules and fixtures live in new scratch folders.
"""
import ast
from concurrent.futures import ThreadPoolExecutor
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys

repo = Path(sys.argv[1]).resolve()
rev = sys.argv[2]
out = Path(sys.argv[3]).resolve()
book = Path("books/book-01-python-foundations-for-financial-mathematics")
src = repo / book
out.mkdir(parents=True, exist_ok=False)
def git(*args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()
assert git("rev-parse", "HEAD") == rev
tree = dict((line.split("\t")[1], line.split()[2]) for line in git("ls-tree", "-r", rev, "--", str(book)).splitlines())
env = {k:v for k,v in os.environ.items() if k in ("PATH", "LANG", "LC_ALL", "TZ", "SYSTEMROOT", "LD_LIBRARY_PATH")}
env.update(PYTHONDONTWRITEBYTECODE="1", MPLBACKEND="Agg", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
pattern = re.compile(r"(?ms)^(```|~~~)python[^\n]*\n(.*?)^\1\s*$")
sources = {}
def source(p):
    if p not in sources:
        raw = p.read_bytes()
        sha = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        relative = str(p.relative_to(repo))
        if sha != tree[relative]:
            raise ValueError(f"pinned blob mismatch: {relative}")
        sources[p] = (sha, [m.group(2) for m in pattern.finditer(raw.decode())])
    return sources[p][1]
def section(ch,n):
    return next((src/f"chapter-{ch:02}").rglob(f"{ch}.{n:02}-*.md"))
def expected_count(code):
    t = ast.parse(code)
    return sum(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test_")
               for c in t.body if isinstance(c,ast.ClassDef) for n in c.body)
def one(task):
    ch,p,i = task
    n = int(p.name.split(".")[1][:2])
    folder = out / f"{ch:02}-{n:02}"
    folder.mkdir()
    refs = []
    def materialize(q,b,name):
        s = source(q)[b]
        dest = folder/name
        dest.parent.mkdir(parents=True, exist_ok=True)
        compile(s,str(dest),"exec")
        dest.write_text(s)
        refs.append({"source":str(q.relative_to(src)), "blob":sources[q][0], "block_zero_based":b,
                     "target":name, "listing_sha256": hashlib.sha256(s.encode()).hexdigest()})
    code = source(p)[i]
    suite = "test_reference"
    if ch==3:
        if n==13: materialize(section(3,12),1,"reproducibility_lab.py")
        if n==14: materialize(p,0,"financial_functions.py")
        if n==15: materialize(section(3,14),0,"financial_functions.py")
    if ch==4 and n==14: materialize(section(4,13),0,"portfolio_holdings_manager.py")
    if 6<=ch<=8 or (ch==17 and n==14):
        imports = {node.module.split(".")[0] for node in ast.walk(ast.parse(code))
                   if isinstance(node,ast.ImportFrom) and node.module}
        own = imports - set(sys.stdlib_module_names) - {"numpy","pandas","scipy","matplotlib","openpyxl"}
        if own:
            if len(own)!=1 or i==0: raise ValueError((p,own))
            materialize(p,i-1,next(iter(own))+".py")
        if ch==7 and n==17:
            materialize(p,0,"panel.py")
        if (ch==7 and n in (5,17)) or (ch==8 and n==13):
            fixture = re.search(r"(?ms)^```csv\n(.*?)^```\s*$",p.read_text()).group(1)
            fixture_name = "holdings.csv" if (ch,n)==(7,5) else "prices.csv"
            (folder/fixture_name).write_text(fixture)
            refs.append({"source":str(p.relative_to(src)), "blob":sources[p][0], "fixture":"csv fence", "target":fixture_name,"listing_sha256":hashlib.sha256(fixture.encode()).hexdigest()})
    if ch==20 and n==15:
        materialize(p,0,"finlib/__init__.py")
        materialize(p,1,"finlib/valuation.py")
    if ch==21:
        names = {5:"time_value",6:"cashflows",7:"loans",8:"bonds",9:"returns",10:"portfolio",11:"statistics",12:"simulation",13:"validation",14:"visualization"}
        if n in (1,2,4,16):
            materialize(p,0,{1:"capstone_architecture",2:"requirements_check",4:"numerical_policy",16:"run_metadata"}[n]+".py")
        if n==3:
            materialize(p,0,"financial_toolkit/__init__.py")
            materialize(p,1,"financial_toolkit/time_value.py")
        if n in range(5,16) or n==17:
            final = min(n,14)
            for k in range(5,final+1):
                materialize(section(21,k),0,"financial_toolkit/"+names[k]+".py")
            materialize(section(21,final),1,"financial_toolkit/__init__.py")
        if n==17:
            materialize(p,0,"examples/integrated_case.py")
            suite="tests/test_reference"
    materialize(p,i,suite+".py")
    # Unittest discovery executes the exact class bodies even when no main guard is provided.
    # Chapter 21.17 tests locate their sibling examples directory by __file__.
    command = [sys.executable,"-W","error::FutureWarning","-m","unittest","discover","-s",str(Path(suite).parent),"-p","test_reference.py","-v"]
    e = dict(env, HOME=str(folder), TMPDIR=str(folder), MPLCONFIGDIR=str(folder/"mplconfig"))
    try:
        proc = subprocess.run(command,cwd=folder,env=e,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=90)
        log, rc = proc.stdout,proc.returncode
    except subprocess.TimeoutExpired as exc:
        log=(exc.stdout or b"").decode(errors="replace")+"\nTIMEOUT\n";rc=124
    (folder/"tests.log").write_text(log)
    match=re.search(r"Ran (\d+) tests? in",log)
    count=int(match.group(1)) if match else 0
    expected=expected_count(code)
    passed=rc==0 and count==expected and count>0 and bool(re.search(r"^OK\s*$",log,re.M))
    return {"chapter":ch,"section":str(p.relative_to(src)),"execution":"assembled" if len(refs)>1 else "standalone",
            "expected_methods":expected,"executed_methods":count,"returncode":rc,"status":"PASS" if passed else "FAIL",
            "reason":None if passed else log[-3500:],"listings":refs,"log":str(folder.relative_to(out)/"tests.log")}

tasks=[]
for ch in [3,4,*range(6,22)]:
    for p in sorted((src/f"chapter-{ch:02}").rglob("*.md")):
        if not re.match(r"\d+\.\d+-",p.name):continue
        for i,code in enumerate(source(p)):
            if "unittest" in code and expected_count(code):
                tasks.append((ch,p,i))
# Detect unexpected additional test suites rather than silently overwrite.
assert len(tasks)==len({(ch,p.name.split(".")[1][:2]) for ch,p,i in tasks})
with ThreadPoolExecutor(max_workers=4) as pool:
    results=list(pool.map(one,tasks))
for r in results:print(r["section"],r["executed_methods"],r["status"],flush=True)
for p,(sha,_) in sources.items():
    raw=p.read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==sha
assert git("rev-parse","HEAD")==rev
data={"revision":rev,"python":sys.version,"platform":platform.platform(),"dependencies":{p:importlib.metadata.version(p) for p in ("numpy","pandas","matplotlib","scipy","openpyxl")},
      "verified_manuscript_blobs":len(sources),"results":results}
(out/"results.json").write_text(json.dumps(data,indent=2)+"\n")
(out/"all-tests.log").write_text("".join("\n===== "+r["section"]+" =====\n"+(out/r["log"]).read_text() for r in results))
print("TOTAL",len(results),sum(r["executed_methods"] for r in results),sum(r["status"]=="PASS" for r in results),flush=True)
sys.exit(0 if all(r["status"]=="PASS" for r in results) else 1)
