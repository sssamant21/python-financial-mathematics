from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
from datetime import date,timedelta
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-17"
def load(pattern,marker):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",raw.decode(),re.S) if marker in b),str(p),"exec"),e);return e
a=load("17.08-*","def discounted_payoff_expectation(");b=load("17.09-*","def log_discount_interpolate(");c=load("17.10-*","def discount_from_zero(")
def algebra():
    assert math.isclose(a["discounted_payoff_expectation"](lambda x:2,lambda x:1,0,1,n=2,rate=.1,horizon=2),2*math.exp(-.2),rel_tol=1e-15)
def dated():
    assert math.isclose(b["log_discount_interpolate"]([1,3],[.9,.8],2),math.sqrt(.72),rel_tol=1e-15)
    assert math.isclose(b["continuous_zero_rate"](.9,2),-math.log(.9)/2,rel_tol=1e-15)
def portfolio():
    assert math.isclose(c["discount_from_zero"](2,.1),math.exp(-.2),rel_tol=1e-15)
    assert math.isclose(c["zero_from_discount"](2,.9),-math.log(.9)/2,rel_tol=1e-15)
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
