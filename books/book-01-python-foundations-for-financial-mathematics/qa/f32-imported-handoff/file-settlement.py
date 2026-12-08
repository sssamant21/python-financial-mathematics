"""External schedule in cents; Section 10.10 FV versus rational posting ledger."""
from fractions import Fraction as F
from pathlib import Path
import json, math, runpy, sys
root=Path(__file__).parent
def unique_fields(pairs):
    out={}
    for key,value in pairs:
        if key in out: raise ValueError("duplicate schedule field: "+key)
        out[key]=value
    return out

x=json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else root/"tied-schedule.json").read_text(encoding="utf-8-sig"),object_pairs_hook=unique_fields)
def validate(x):
    fields={"opening","payments","closing","settlement"}
    if not isinstance(x,dict) or set(x)!=fields:
        raise ValueError("invalid schedule fields")
    p,c=x["payments"],x["closing"]
    if not isinstance(p,list) or not isinstance(c,list) or not p or len(c)!=len(p):
        raise ValueError("invalid schedule length")
    if any(type(v) is not int or not 0<=v<=2**53-1 for v in [x["opening"],x["settlement"],*p,*c]):
        raise ValueError("invalid schedule cents")
    b=x["opening"]
    for pay,close in zip(p,c):
        base=b-pay
        b=base+round(F(base,100))
        if base<0 or b!=close: raise ValueError("invalid schedule close")
    if b!=x["settlement"]: raise ValueError("invalid schedule settlement")

validate(x)
snapshot=json.dumps(x,sort_keys=True)
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    fv=runpy.run_path(str(root/"review.py"))["env"]["fv"]
due=x["opening"]
flows=[]
adjust=[]
for month,(p,close) in enumerate(zip(x["payments"],x["closing"],strict=True),1):
    flows.append((0,due-p) if month==1 else (month-1,-p))  # net simultaneous integer cents before float valuation
    base=due-p
    exact=F(base,100)
    due=base+round(exact)
    if due!=close: raise ValueError("posted close mismatch")
    adjust.append((month,due-base-exact))
if due!=x["settlement"]: raise ValueError("posted settlement mismatch")
flows.append((month,-due))
# Carry each full 100 cents as 101 at the next date before float valuation.
if month<=2 and flows[0][1]>=2**52:
    for i in range(month):
        blocks,remainder=divmod(flows[i][1],100)
        flows[i]=(i,remainder)
        flows[i+1]=(i+1,flows[i+1][1]+101*blocks)
# Terminal value of the signed rounding adjustments, in exact cents.
correction=sum(amount*F(101,100)**(month-period) for period,amount in adjust)
float_adjust=[(period,float(amount)) for period,amount in adjust]
if json.dumps(x,sort_keys=True)!=snapshot: raise ValueError("validated schedule changed")
def flow_signature(items):
    return tuple((type(row),tuple((type(v),v) for v in row)) for row in items)

reports=[]
for items,target in [(flows,float(-correction)),(flows+float_adjust,0.)]:
    original_items=flow_signature(items)
    got=fv(items,.01,month)
    if type(got) not in (int,float): raise TypeError("invalid FV return type")
    if flow_signature(items)!=original_items: raise ValueError("FV arguments changed")
    if json.dumps(x,sort_keys=True)!=snapshot: raise ValueError("validated schedule changed")
    # Never substitute a rational result for a nonfinite or half-cent discrepancy.
    if type(got) is int and abs(got)>sys.float_info.max:
        raise ValueError("FV return outside float range")
    if not math.isfinite(got) or abs(F(got)-F(target)) >= F(1,2):
        raise ValueError("material FV discrepancy")
    if not math.isclose(got,target,abs_tol=1e-12,rel_tol=0):
        # Revalue independently in rational cents; disclose loss in the float path.
        print(f"float residual {got!r}; using exact cents",file=sys.stderr)
        exact_items=flows if items is flows else flows+adjust
        got=float(sum(v*F(101,100)**(month-k) for k,v in exact_items))
    if not math.isclose(got,target,abs_tol=1e-12,rel_tol=0): raise ValueError("unreconciled residual")
    reports.append(f"month {month}: residual {got:.9f} cents; expected {target}")
print(*reports,sep="\n")
