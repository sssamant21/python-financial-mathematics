from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
from fractions import Fraction as F
import re,hashlib,math
base=Path(__file__).resolve().parents[2]/"chapter-15"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(re.findall(r"```python\n(.*?)\n```",raw.decode(),re.S)[0],str(p),"exec"),e);return e
a,b,c,d=(load(p) for p in ("15.01-*","15.04-*","15.05-*","15.06-*"))
def descriptive():
    r=a["describe"]([1,2,4]);assert math.isclose(r["sample_sd"],math.sqrt(7/3),rel_tol=1e-15)
    assert math.isclose(a["geometric_mean_return"]([.1,.2]),math.sqrt(1.32)-1,rel_tol=1e-14)
def shape():
    r=b["standardized_moments"]([1,2,4]);v=[F(1),F(2),F(4)];m=sum(v)/3;mom=lambda k:sum((x-m)**k for x in v)/3
    assert math.isclose(r["skewness"],float(mom(3))/float(mom(2))**1.5,rel_tol=1e-15)
def corr(e,fn):
    # Centered x=(-1,0,1), y=(-4/3,-1/3,5/3): 3/sqrt(28/3).
    assert math.isclose(e[fn]([1,2,3],[1,2,4]),3/math.sqrt(28/3),rel_tol=1e-15)
    assert math.isclose(e[fn]([1,2,3],[1e-200,2e-200,4e-200]),3/math.sqrt(28/3),rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("describe",descriptive),("shape",shape),("covariance correlation",lambda:corr(c,"correlation")),("Pearson",lambda:corr(d,"pearson"))):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",20-fail,fail)
raise SystemExit(bool(fail))
