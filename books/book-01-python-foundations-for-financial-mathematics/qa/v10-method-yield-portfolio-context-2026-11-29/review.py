from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
from datetime import date,timedelta
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-17"
def load(pattern,marker):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",raw.decode(),re.S) if marker in b),str(p),"exec"),e);return e
a=load("17.02-*","def implied_rate(");b=load("17.04-*","def dated_xnpv(");c=load("17.07-*","def portfolio_stats(")
def algebra():
    assert math.isclose(a["implied_rate"](100,150,2),math.sqrt(1.5)-1,rel_tol=1e-15)
    assert all(math.isclose(abs(v),math.sqrt(2),rel_tol=1e-15) for v in a["quadratic"](1,0,-2))
def dated():
    t=date(2025,1,1);r=b["dated_xnpv"](.1,t,[(t, -100),(t+timedelta(days=180),110)])
    assert math.isclose(r,-100+110/1.1**(180/365),rel_tol=1e-14)
def portfolio():
    r=c["portfolio_stats"](.6,[.1,.2],[[.04,.01],[.01,.09]])
    assert math.isclose(r["volatility"],math.sqrt(.0336),rel_tol=1e-15)
    grid=c["grid_max_sharpe"]([.1,.2],[[.04,.01],[.01,.09]],0.,steps=4)
    def score(w):return (.1*w+.2*(1-w))/math.sqrt(.04*w*w+.09*(1-w)**2+.02*w*(1-w))
    assert math.isclose(grid["sharpe"],max(score(i/4) for i in range(5)),rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("algebra",algebra),("dated",dated),("portfolio",portfolio)):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",15-fail,fail)
raise SystemExit(bool(fail))
