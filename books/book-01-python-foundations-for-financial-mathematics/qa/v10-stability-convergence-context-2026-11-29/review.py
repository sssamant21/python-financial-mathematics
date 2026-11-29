from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
from datetime import date,timedelta
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-17"
def load(pattern,marker):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",raw.decode(),re.S) if marker in b),str(p),"exec"),e);return e
a=load("17.11-*","def stable_discount(");b=load("17.12-*","def fine_error_estimate(")
def algebra():
    assert math.isclose(a["stable_discount"](.1,2),math.exp(-.2),rel_tol=1e-15)
    assert math.isclose(a["continuous_annuity"](.1,2,100),-100*math.expm1(-.2)/.1,rel_tol=1e-15)
    assert math.isclose(a["stable_log_return"](100,110),math.log(1.1),rel_tol=1e-15)
    assert math.isclose(a["stable_compound"](.1,3),1.1**3,rel_tol=1e-15)
    assert all(math.isclose(abs(v),math.sqrt(2),rel_tol=1e-15) for v in a["quadratic_real_roots"](1,0,-2))
def dated():
    assert math.isclose(b["fine_error_estimate"](1,2,1.5),1/(2**1.5-1),rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("stability",algebra),("convergence",dated)):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",10-fail,fail)
raise SystemExit(bool(fail))
