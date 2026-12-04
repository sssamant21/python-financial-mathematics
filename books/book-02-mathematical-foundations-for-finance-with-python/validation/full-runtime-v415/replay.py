"""Run from clean detached checkout; argument: output gzip path outside checkout."""
import concurrent.futures, datetime, gzip, hashlib, importlib.metadata, json, os, platform, subprocess, sys
from pathlib import Path
def git(*args):
    return subprocess.check_output(["git",*args],text=True).strip()
def utc(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
pin=git("rev-parse","HEAD")
assert not git("status","--porcelain") and git("rev-parse","--abbrev-ref","HEAD")=="HEAD"
discover=next(Path("books").glob("book-02*/validation/runtime-preflight/discover.py"))
m=json.loads(subprocess.check_output([sys.executable,str(discover),pin]))
def verify():
    for p,sha in m["required"]:
        data=Path(p).read_bytes()
        assert hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==sha,p
verify()
record=dict(manifest=m,start=utc(),dirty_before=False,python=sys.version,platform=platform.platform(),
            numpy=importlib.metadata.version("numpy"),compiled=[],scripts=[],command="python -B <basename> from script directory",workers=4)
for p,_ in m["required"]:
    if p.endswith(".py"):
        compile(Path(p).read_bytes(),p,"exec")
        record["compiled"].append(p)
def run(p):
    f=Path(p)
    try:
        r=subprocess.run([sys.executable,"-B",f.name],cwd=f.parent,env=dict(os.environ,OPENBLAS_NUM_THREADS="1",PYTHONDONTWRITEBYTECODE="1"),text=True,capture_output=True,timeout=120)
        return [p,r.returncode,r.stdout,r.stderr]
    except subprocess.TimeoutExpired:
        return [p,None,"","timeout after 120s"]
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    record["scripts"]=list(pool.map(run,m["scripts"]))
verify()
record.update(verified_before_after=True,end=utc(),status_after=git("status","--porcelain"))
with gzip.open(sys.argv[1],"wt") as out: json.dump(record,out)
print(len(record["compiled"]),len(record["scripts"]),[(p,c) for p,c,*_ in record["scripts"] if c!=0],record["status_after"])
