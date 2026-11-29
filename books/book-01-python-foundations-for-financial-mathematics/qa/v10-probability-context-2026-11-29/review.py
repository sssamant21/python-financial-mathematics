from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-14"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(re.findall(r"```python\n(.*?)\n```",raw.decode(),re.S)[0],str(p),"exec"),e);return e
a,b=(load(p) for p in ("14.10-*","14.11-*"))
def sd():
    assert math.isclose(a["standard_deviation"]({0:.5,3:.5}),1.5,rel_tol=1e-15)
    assert math.isclose(a["standard_deviation"]({0:.25,2:.75}),math.sqrt(.75),rel_tol=1e-15)
    assert math.isclose(a["standard_deviation"]({0:.5,1e-200:.5}),5e-201,rel_tol=1e-15)
def corr():
    assert math.isclose(b["correlation"]([1,2,3],[1,2,4]),3/math.sqrt(28/3),rel_tol=1e-15)
    assert math.isclose(b["correlation"]([1,2,3],[-1,-2,-4]),-3/math.sqrt(28/3),rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("PMF SD",sd),("correlation",corr)):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",10-fail,fail)
raise SystemExit(bool(fail))
