from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
from fractions import Fraction as F
import re,hashlib,math
p=next((Path(__file__).resolve().parents[2]/"chapter-15").glob("15.14-*"));raw=p.read_bytes()
print("source SHA256",hashlib.sha256(raw).hexdigest())
e={"__name__":"review"};exec(compile(re.findall(r"```python\n(.*?)\n```",raw.decode(),re.S)[0],str(p),"exec"),e)
def check(ctx):
    with localcontext(ctx) as active:
        before=(active.prec,active.Emax,active.Emin,active.rounding,dict(active.flags),dict(active.traps))
        assert e["sample_sd"]([1,2,4])==math.sqrt(7/3) or math.isclose(e["sample_sd"]([1,2,4]),math.sqrt(7/3),rel_tol=1e-15)
        assert math.isclose(e["sample_sd"]([0.,1e-200]),1e-200/math.sqrt(2),rel_tol=1e-15)
        lo,hi=e["normal_mean_ci"]([1,2,3]);half=1.9599639845400536/math.sqrt(3)
        assert math.isclose(lo,2-half,rel_tol=1e-15) and math.isclose(hi,2+half,rel_tol=1e-15)
        assert before==(active.prec,active.Emax,active.Emin,active.rounding,dict(active.flags),dict(active.traps))
tests=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted exponent",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in tests:
    try:check(ctx)
    except Exception as exc:fail+=1;print("FAIL",name,repr(exc))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
