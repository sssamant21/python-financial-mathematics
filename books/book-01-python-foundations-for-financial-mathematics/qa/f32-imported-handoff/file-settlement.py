"""External schedule in cents; Section 10.10 FV versus rational posting ledger."""
from fractions import Fraction as F
from pathlib import Path
import json, math, runpy
root=Path(__file__).parent
x=json.loads((root/"tied-schedule.json").read_text())
fv=runpy.run_path(str(root/"review.py"))["env"]["fv"]
due=x["opening"]
flows=[(0,due)]
adjust=[]
for month,(p,close) in enumerate(zip(x["payments"],x["closing"],strict=True),1):
    flows.append((month-1,-p))
    base=due-p
    exact=F(base,100)
    due=base+round(exact)
    assert due==close
    adjust.append((month,float(due-base-exact)))
assert due==x["settlement"]
flows.append((month,-due))
assert adjust==[(1,0.5),(2,-0.5)]
for items,target in [(flows,-.005),(flows+adjust,0.)]:
    got=fv(items,.01,month)
    assert math.isclose(got,target,abs_tol=1e-12,rel_tol=0)
    print(f"month {month}: residual {got:.9f} cents; expected {target}")
