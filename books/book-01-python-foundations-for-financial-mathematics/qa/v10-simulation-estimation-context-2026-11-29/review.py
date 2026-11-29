from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-18"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",raw.decode(),re.S) if "def _sqrt(" in b),str(p),"exec"),e);return e
a,b,c,d=(load(p) for p in ("18.01-*","18.04-*","18.08-*","18.09-*"))
def verify(m,fn,key,reference):
    r=m[fn]([1,2,4],*reference)
    assert math.isclose(r[key],math.sqrt(7/9),rel_tol=1e-15)
    tiny=m[fn]([1e-200,2e-200],*reference)
    assert math.isclose(tiny[key],5e-201,rel_tol=1e-15)
    if "normal_95_interval" in r:
        lo,hi=r["normal_95_interval"];half=1.96*math.sqrt(7/9)
        assert math.isclose(lo,7/3-half,rel_tol=1e-15) and math.isclose(hi,7/3+half,rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("fundamentals",lambda:verify(a,"summarize","standard_error",[1])),("outcomes",lambda:verify(b,"summarize","standard_error_mean",[1])),("estimation",lambda:verify(c,"estimate_mean","standard_error",[])),("convergence",lambda:verify(d,"summary","estimated_se",[1]))):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",20-fail,fail)
raise SystemExit(bool(fail))
