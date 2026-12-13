"""Compare retained outcomes to independently enumerated pinned paths and object IDs."""
import gzip,json,subprocess
from pathlib import Path
here=Path(__file__).resolve().parent
with gzip.open(here/"runtime.json.gz") as stream: r=json.load(stream)
m=r["manifest"]
assert m["pin"]=="ec771cd07e8f04b52d4e181009a6544fe5bf7511" and r["dirty_before"] is False
prefix=here.parents[1].relative_to(here.parents[3]).as_posix()
tree=subprocess.check_output(["git","ls-tree","-r",m["pin"],"--",prefix],cwd=here.parents[3],text=True)
required={}
for row in tree.splitlines():
    meta,p=row.split("\t",1)
    if p.endswith(".py") or p==prefix+"/chapter-01/data/section-1.14-cases.json":
        required[p]=meta.split()[2]
assert sorted(required.items())==sorted(map(tuple,m["required"]))
py=sorted(p for p in required if p.endswith(".py"))
checks=sorted(p for p in py if Path(p).name.startswith(("check_","test_")))
assert sorted(r["compiled"])==py and sorted(m["scripts"])==checks
assert sorted(s[0] for s in r["scripts"])==checks and r["verified_before_after"]
failed=[(s[0],s[1]) for s in r["scripts"] if s[1]!=0]
print(f"{len(required)} blobs, {len(py)} compiled, {len(checks)-len(failed)}/{len(checks)} passed")
print("Failures:",failed)
assert not failed and not r["status_after"]
