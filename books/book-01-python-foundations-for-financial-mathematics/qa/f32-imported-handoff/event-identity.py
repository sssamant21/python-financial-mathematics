"""Supplemental provenance check for a known event manifest, before aggregation."""
from pathlib import Path
import csv,subprocess,sys,tempfile
root=Path(__file__).parent
manifest={"C1":("combined",0,100),"S1":("split",0,60),"D1":("delayed",1,60),
          "S2":("split",0,40),"D2":("delayed",0,40)}
def project(rows):
    seen=set()
    for key,case,month,cents in rows:
        if key in seen or manifest.get(key)!=(case,int(month),int(cents)):
            raise ValueError("duplicate or mismatched event")
        seen.add(key)
    if seen!=set(manifest): raise ValueError("missing event")
    return [r[1:] for r in rows]
with (root/"identified-payments.csv").open(newline="") as f:
    reader=csv.reader(f)
    assert next(reader)==["id","case","month","cents"]
    rows=list(reader)
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/"events.csv"
    with p.open("w",newline="") as f:
        w=csv.writer(f);w.writerow(("case","month","cents"));w.writerows(project(rows[::-1]))
    subprocess.run([sys.executable,(root/"dated-adapter.py").resolve(),p],check=True)
# Swapping IDs alone leaves every financial amount and month exactly unchanged.
for change in ("swap","duplicate","missing"):
    edited=[r[:] for r in rows]
    if change=="swap": edited[1][0],edited[2][0]=edited[2][0],edited[1][0]
    elif change=="duplicate": edited[2][0]=edited[1][0]
    else: edited.pop()
    try: project(edited)
    except ValueError as exc: print(change,"rejected:",exc)
    else: raise AssertionError(change)
