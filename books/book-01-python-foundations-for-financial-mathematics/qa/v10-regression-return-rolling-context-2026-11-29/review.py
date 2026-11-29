from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
import re,hashlib,math
base=Path(__file__).resolve().parents[2]/"chapter-15"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(re.findall(r"```python\n(.*?)\n```",raw.decode(),re.S)[0],str(p),"exec"),e);return e
a,b,c=(load(p) for p in ("15.10-*","15.11-*","15.12-*"))
def regression():
    r=a["ols_simple"]([1,2,3],[1,2,4])
    assert r["slope"]==1.5 and math.isclose(r["slope_standard_error"],math.sqrt(1/12),rel_tol=1e-15)
def returns():
    assert math.isclose(b["sample_volatility"]([1,2,4]),math.sqrt(7/3),rel_tol=1e-15)
    assert math.isclose(b["sample_volatility"]([0.,1e-200]),1e-200/math.sqrt(2),rel_tol=1e-15)
    assert math.isclose(b["log_returns"]([1,3])[0],math.log(3),rel_tol=1e-15)
    assert math.isclose(b["geometric_mean"]([1.,2.]),math.sqrt(6)-1,rel_tol=1e-15)
def rolling():
    assert math.isclose(c["rolling_sample_std"]([1,2,4],3)[0],math.sqrt(7/3),rel_tol=1e-15)
    assert math.isclose(c["rolling_sample_std"]([0.,1e-200],2)[0],1e-200/math.sqrt(2),rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("regression",regression),("returns",returns),("rolling",rolling)):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",15-fail,fail)
raise SystemExit(bool(fail))
