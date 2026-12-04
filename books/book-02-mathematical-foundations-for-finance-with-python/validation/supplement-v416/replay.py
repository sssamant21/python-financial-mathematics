"""Run from clean V-415 source checkout; pass the retained runtime.json.gz."""
import gzip, hashlib, json, subprocess, sys
from pathlib import Path
def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()
with gzip.open(sys.argv[1]) as stream:
    full = json.load(stream)
pin = git("rev-parse", "HEAD")
assert pin == full["manifest"]["pin"] and not git("status", "--porcelain")
manifest = dict(full["manifest"]["required"])
routine = {p for p, code, *_ in full["scripts"] if code == 0}
paths = sorted(Path("books").glob("book-02*/validation/assessment-*/**/*.py"))
assert {str(p) for p in paths} == {p for p in manifest if "/validation/assessment-" in p and p.endswith(".py")}
record = {"pin": pin, "already_in_full_run": [], "supplemental": []}
for path in paths:
    p = str(path)
    data = path.read_bytes()
    assert hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == manifest[p]
    if p in routine:
        record["already_in_full_run"].append(p)
        continue
    r = subprocess.run([sys.executable,"-B",p],capture_output=True,text=True,timeout=60)
    record["supplemental"].append(dict(path=p,blob=manifest[p],exit_code=r.returncode,stdout=r.stdout,stderr=r.stderr))
print(json.dumps(record,indent=2))
assert all(s["exit_code"]==0 for s in record["supplemental"]) and not git("status","--porcelain")
