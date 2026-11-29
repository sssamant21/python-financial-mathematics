from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-16"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",raw.decode(),re.S) if "def root(" in b),str(p),"exec"),e);return e
a,b,c=(load(p) for p in ("16.12-*","16.15-*","16.16-*"))
cov=[[.04,.01],[.01,.09]]
def verify(m,fn,key):
    r=m[fn]([.6,.4],[.1,.2],cov)
    assert math.isclose(r["volatility"],math.sqrt(.0336),rel_tol=1e-15)
    assert math.isclose(r[key],.14,rel_tol=1e-15)
    if "volatility_contributions" in r:
        assert math.isclose(sum(r["volatility_contributions"]),math.sqrt(.0336),rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("efficient",lambda:verify(a,"evaluate","expected_return")),("project",lambda:verify(b,"report","expected_return")),("assessment",lambda:verify(c,"portfolio_stats","mean"))):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",15-fail,fail)
raise SystemExit(bool(fail))
