from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,FloatOperation,ROUND_DOWN
from fractions import Fraction as F
import re,hashlib,math
base=Path(__file__).resolve().parents[2]/"chapter-11"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",raw.decode(),re.S) if "def payment(" in b),str(p),"exec"),e);return e
a,b,c,d=(load(p) for p in ("11.02-*","11.03-*","11.04-*","11.06-*"))
def total(e,fn):
    for r in (.01,1e-200):
        rate=F(r);L=F(1000);n=12
        amount=L*rate/(1-(1+rate)**(-n));want=float(n*amount-L)
        assert math.isclose(e[fn](1000,r,n),want,rel_tol=1e-15)
def balloon():
    r=F(.01);disc=(1+r)**-12
    assert math.isclose(c["payment_with_balloon"](1000,.01,12,100),float((1000-100*disc)*r/(1-disc)),rel_tol=1e-15)
def balance():
    for v in (.01,1e-200):
        r=F(v);L=F(1000);n=12;k=5
        amount=L*r/(1-(1+r)**-n);remaining=L*(1+r)**k-amount*((1+r)**k-1)/r
        assert math.isclose(d["retrospective_balance"](1000,v,n,k),float(remaining),rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("float operation",Context(traps=[FloatOperation])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("total 11.2",lambda:total(a,"interest_total")),("total 11.3",lambda:total(b,"total_interest")),("balloon",balloon),("balance",balance)):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",24-fail,fail)
raise SystemExit(bool(fail))
