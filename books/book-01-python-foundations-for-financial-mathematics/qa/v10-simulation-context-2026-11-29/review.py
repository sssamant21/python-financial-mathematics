from pathlib import Path
from decimal import Context,localcontext,Inexact,Rounded,ROUND_DOWN
import math,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-18"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",raw.decode(),re.S) if "def _sqrt(" in b),str(p),"exec"),e);return e
a,b,c=(load(p) for p in ("18.02-*","18.05-*","18.06-*"))
def rng_summary():
    r=a["summary"]([1,2,4]);assert math.isclose(r["standard_error"],math.sqrt(7/9),rel_tol=1e-15)
def terminal():
    assert math.isclose(b["expected_terminal"](100,.1,.2),100*math.exp(.12),rel_tol=1e-15)
    assert math.isclose(b["summarize"]([1,2,4],1)["standard_error_terminal"],math.sqrt(7/9),rel_tol=1e-15)
    assert math.isclose(b["summarize"]([1e-200,2e-200],1)["standard_error_terminal"],5e-201,rel_tol=1e-15)
def paths():
    assert math.isclose(c["expected_terminal"](100,.1,2),100*math.exp(.2),rel_tol=1e-15)
    assert math.isclose(c["summarize_terminal"]([[1],[2],[4]])["standard_error"],math.sqrt(7/9),rel_tol=1e-15)
    assert math.isclose(c["summarize_terminal"]([[1e-200],[2e-200]])["standard_error"],5e-201,rel_tol=1e-15)
contexts=[("default",Context()),("inexact",Context(traps=[Inexact])),("rounded",Context(traps=[Rounded])),("restricted",Context(Emin=-9,Emax=9)),("rounding",Context(prec=3,rounding=ROUND_DOWN))]
fail=0
for name,ctx in contexts:
    for label,fn in (("RNG",rng_summary),("terminal",terminal),("paths",paths)):
        try:
            with localcontext(ctx) as z:
                before=(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps));fn()
                assert before==(z.prec,z.Emin,z.Emax,z.rounding,dict(z.flags),dict(z.traps))
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
print("SUMMARY",15-fail,fail)
raise SystemExit(bool(fail))
