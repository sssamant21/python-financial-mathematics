from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
from datetime import date,timedelta
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-15"
def load(pattern,marker):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",raw.decode(),re.S) if marker in b),str(p),"exec"),e);return e
a=load("15.03-*","def moments(");b=load("15.15-*","def sd(")
def algebra():
    r=a["moments"]([1,2,4]);assert math.isclose(r["standard_deviation"],math.sqrt(7/3),rel_tol=1e-15)
    assert math.isclose(a["scaled_volatility"](.2,12),.2*math.sqrt(12),rel_tol=1e-15)
def dated():
    assert math.isclose(b["sd"]([1,2,4]),math.sqrt(7/3),rel_tol=1e-15)
    assert math.isclose(b["sd"]([0.,1e-200]),1e-200/math.sqrt(2),rel_tol=1e-15)
    assert math.isclose(b["corr"]([1,2,3],[1,2,4]),3/math.sqrt(28/3),rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("moments",algebra),("assessment",dated)):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",10-fail,fail)
raise SystemExit(bool(fail))
