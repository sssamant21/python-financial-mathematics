from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-18"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",raw.decode(),re.S) if "def _sqrt(" in b),str(p),"exec"),e);return e
a,b=(load(p) for p in ("18.10-*","18.11-*"))
def mean():
    r=a["mean_interval"]([1,2,4],2);se=math.sqrt(7/9);assert math.isclose(r["standard_error"],se,rel_tol=1e-15)
    assert all(math.isclose(x,y,rel_tol=1e-15) for x,y in zip(r["interval"],(7/3-2*se,7/3+2*se)))
def wilson():
    lo,hi=a["wilson_interval"](3,10,2);p=.3;den=1+4/10;center=(p+.2)/den;radius=2*math.sqrt(p*(1-p)/10+4/400)/den
    assert math.isclose(lo,center-radius,rel_tol=1e-15) and math.isclose(hi,center+radius,rel_tol=1e-15),(lo,hi)
def portfolio():
    r=b["summarize"]([(0,0,1),(0,0,2),(0,0,4)],100)
    assert math.isclose(r["return_sd"],math.sqrt(7/3),rel_tol=1e-15)
    assert math.isclose(b["summarize"]([(0,0,1e-200),(0,0,2e-200)],100)["return_sd"],1e-200/math.sqrt(2),rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("mean",mean),("Wilson",wilson),("portfolio",portfolio)):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",15-fail,fail)
raise SystemExit(bool(fail))
