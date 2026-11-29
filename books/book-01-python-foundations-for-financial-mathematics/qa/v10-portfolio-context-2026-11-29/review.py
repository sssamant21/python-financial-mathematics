from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-16"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"```python\n(.*?)\n```",raw.decode(),re.S) if "def root(" in b),str(p),"exec"),e);return e
a,b,c,d=(load(p) for p in ("16.04-*","16.05-*","16.06-*","16.08-*"))
cov=[[.04,.01],[.01,.09]]
def scenario():
    r=a["scenario_portfolio_distribution"]([.5,.5],[.25,.75],[[0.,0.],[2.,2.]])
    assert r["mean"]==1.5 and math.isclose(r["sd"],math.sqrt(.75),rel_tol=1e-15)
def correlation():
    r=b["correlation_matrix"](cov)
    assert math.isclose(r[0][1],1/6,rel_tol=1e-15)
def volatility():
    assert math.isclose(c["volatility"]([.6,.4],cov),math.sqrt(.0336),rel_tol=1e-15)
    assert math.isclose(c["volatility"]([1.],[[1e-300]]),1e-150,rel_tol=1e-15)
def diversity():
    assert math.isclose(d["diversification_benefit"]([.6,.4],cov),.24-math.sqrt(.0336),rel_tol=1e-15)
    assert math.isclose(d["diversification_ratio"]([.6,.4],cov),.24/math.sqrt(.0336),rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("scenario",scenario),("correlation",correlation),("volatility",volatility),("diversity",diversity)):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",20-fail,fail)
raise SystemExit(bool(fail))
