from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
import re,hashlib,math
p=next((Path(__file__).resolve().parents[2]/"chapter-15").glob("15.08-*"));raw=p.read_bytes()
print("source SHA256",hashlib.sha256(raw).hexdigest())
e={"__name__":"review"};exec(compile(re.findall(r"```python\n(.*?)\n```",raw.decode(),re.S)[0],str(p),"exec"),e)
def check(ctx):
    with localcontext(ctx) as active:
        before=(active.prec,active.Emax,active.Emin,active.rounding,dict(active.flags),dict(active.traps))
        m,se=e["sample_mean_se"]([1,2,3]);assert m==2 and math.isclose(se,1/math.sqrt(3),rel_tol=1e-15)
        m,se=e["sample_mean_se"]([0.,1e-200]);assert m==5e-201 and math.isclose(se,5e-201,rel_tol=1e-15)
        lo,hi=e["mean_ci"]([1,2,3],2);half=2/math.sqrt(3)
        assert math.isclose(lo,2-half,rel_tol=1e-15) and math.isclose(hi,2+half,rel_tol=1e-15)
        lo,hi=e["wilson_proportion_ci"](3,10,2)
        # Independent center +/- radius Wilson formula.
        ph=.3;den=1+4/10;center=(ph+2/10)/den;radius=2*math.sqrt(ph*(1-ph)/10+4/400)/den
        assert math.isclose(lo,center-radius,rel_tol=1e-15) and math.isclose(hi,center+radius,rel_tol=1e-15)
        assert before==(active.prec,active.Emax,active.Emin,active.rounding,dict(active.flags),dict(active.traps))
tests=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted exponent",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in tests:
    try:check(ctx)
    except Exception as exc:fail+=1;print("FAIL",name,repr(exc))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
