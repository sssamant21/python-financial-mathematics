from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
import re,hashlib,math
base=Path(__file__).resolve().parents[2]/"chapter-15"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(re.findall(r"```python\n(.*?)\n```",raw.decode(),re.S)[0],str(p),"exec"),e);return e
a=load("15.07-*");b=load("15.09-*")
def sampling():
    assert math.isclose(a["standard_error_mean"]([1,2,3]),1/math.sqrt(3),rel_tol=1e-15)
    assert math.isclose(a["standard_error_mean"]([0.,1e-200]),5e-201,rel_tol=1e-15)
    assert math.isclose(a["finite_population_correction"](10,100),math.sqrt(90/100),rel_tol=1e-15)
def hypothesis():
    assert math.isclose(b["one_sample_t_statistic"]([1,2,3]),2*math.sqrt(3),rel_tol=1e-15)
    assert math.isclose(b["one_sample_t_statistic"]([-1,-2,-3]),-2*math.sqrt(3),rel_tol=1e-15)
    assert math.isclose(b["one_sample_t_statistic"]([1,2,3],2+1e-15),-1e-15*math.sqrt(3),rel_tol=1e-15)
    assert b["one_sample_t_statistic"]([1,2,3],2)==0
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("sampling",sampling),("hypothesis",hypothesis)):
        try:
            with localcontext(ctx) as c:
                before=(c.prec,c.Emin,c.Emax,c.rounding,dict(c.flags),dict(c.traps));fn()
                assert before==(c.prec,c.Emin,c.Emax,c.rounding,dict(c.flags),dict(c.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",10-fail,fail)
raise SystemExit(bool(fail))
