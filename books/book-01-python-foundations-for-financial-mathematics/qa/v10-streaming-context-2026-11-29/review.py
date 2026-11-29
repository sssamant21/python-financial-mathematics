from pathlib import Path
from fractions import Fraction as F
from decimal import Context,localcontext,Decimal,Inexact,Rounded,ROUND_DOWN,ROUND_HALF_EVEN
import hashlib,re
p=next((Path(__file__).resolve().parents[2]/"chapter-18").glob("18.13-*"))
raw=p.read_bytes();print("source SHA256",hashlib.sha256(raw).hexdigest())
e={"__name__":"review"};exec(compile(re.findall(r"~~~python\n(.*?)\n~~~",raw.decode(),re.S)[0],str(p),"exec"),e)
def check(values,ctx):
    s=e["RunningStats"]()
    for v in values:s.update(v)
    q=F(s.m2)/((s.count-1)*s.count)
    with localcontext(Context(prec=150,rounding=ROUND_HALF_EVEN)):
        expected=float((Decimal(q.numerator)/Decimal(q.denominator)).sqrt())
    with localcontext(ctx) as active:
        before=(active.prec,active.rounding,active.Emin,active.Emax,dict(active.flags),dict(active.traps))
        got=s.standard_error()
        after=(active.prec,active.rounding,active.Emin,active.Emax,dict(active.flags),dict(active.traps))
        assert got==expected,(got,expected)
        assert before==after
ordinary=[80,100,120];tiny=[0.,4e-162]+[0.]*30
tests=[("default",lambda:check(ordinary,Context())),
("inexact trapped",lambda:check(ordinary,Context(traps=[Inexact]))),
("rounded trapped",lambda:check(ordinary,Context(traps=[Rounded]))),
("restricted exponent small",lambda:check(tiny,Context(Emin=-9,Emax=9))),
("round-down low precision",lambda:check(ordinary,Context(prec=3,rounding=ROUND_DOWN))),
("zero with traps",lambda:check([100,100],Context(traps=[Inexact,Rounded])))]
fail=0
for name,fn in tests:
    try:fn()
    except Exception as exc:fail+=1;print("FAIL",name,repr(exc))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
