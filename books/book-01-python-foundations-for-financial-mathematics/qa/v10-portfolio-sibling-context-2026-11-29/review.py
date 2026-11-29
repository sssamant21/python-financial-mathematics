from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-16"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"```python\n(.*?)\n```",raw.decode(),re.S) if "def root(" in b),str(p),"exec"),e);return e
a,b,c,d=(load(p) for p in ("16.07-*","16.09-*","16.10-*","16.11-*"))
cov=[[.04,.01],[.01,.09]]
def vol(m):
    assert math.isclose(m["portfolio_volatility"]([.6,.4],cov),math.sqrt(.0336),rel_tol=1e-15)
    assert math.isclose(m["portfolio_volatility"]([1.],[[1e-300]]),1e-150,rel_tol=1e-15)
def two():
    r=b["portfolio"](.6,.1,.2,.2,.3,1/6)
    assert math.isclose(r["volatility"],math.sqrt(.0336),rel_tol=1e-15)
def multi():
    r=c["portfolio_statistics"]([.6,.4],[.1,.2],cov)
    assert math.isclose(r["volatility"],math.sqrt(.0336),rel_tol=1e-15)
    assert math.isclose(r["expected_return"],.14,rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("volatility",lambda:vol(a)),("two asset",two),("multi asset",multi),("diversification",lambda:vol(d))):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",20-fail,fail)
raise SystemExit(bool(fail))
