from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-13"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"```python\n(.*?)\n```",raw.decode(),re.S) if "def _root(" in b),str(p),"exec"),e);return e
modules=[load(p) for p in ("13.11-*","13.13-*","13.14-*","13.15-*")]
def check(e,fn,geo):
    assert math.isclose(e[fn]([0,.1,.3]),math.sqrt(7/300),rel_tol=1e-15)
    assert math.isclose(e[fn]([0.,1e-200]),1e-200/math.sqrt(2),rel_tol=1e-15)
    if geo:assert math.isclose(e["geometric"]([.1,.2]),math.sqrt(1.32)-1,rel_tol=1e-14)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for e,fn,geo in zip(modules,("sample_volatility","sample_std","sample_vol","sample_volatility"),(False,False,True,True)):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));check(e,fn,geo)
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,fn,repr(exc))
        else:print("PASS",name,fn)
print("SUMMARY",20-fail,fail)
raise SystemExit(bool(fail))
