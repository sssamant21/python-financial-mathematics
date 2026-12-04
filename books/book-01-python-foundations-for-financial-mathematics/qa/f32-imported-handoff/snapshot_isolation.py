"""A producer may reuse its mutable fixture object to prepare the next snapshot."""
import copy,runpy
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name("review.py")))
record=copy.deepcopy(h["ctx"]["inputs"][0])
day=record["as_of"]
old=h["build_index"]([record])
record.update(as_of="2026-12-05",annual_contribution="20.00")
record["return_scenarios"][0]="0.5"
new=h["build_index"]([record])
a=h["resolve"](old,day,"A",0,"0")
b=h["resolve"](new,"2026-12-05","A",0,"0.5")
# One deposit at the end: old 100+10; new 100*1.5+20.
for rec,want in ((a,110),(b,170)):
    got=h["env"]["fv"]([(0,float(rec["initial_investment"])),(1,float(rec["annual_contribution"]))],float(rec["return_scenarios"][0]),1)
    assert got==want
print("Reused producer object preserved both dated results, 110 and 170")
