from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext
import re,hashlib,math
p=next((Path(__file__).resolve().parents[2]/"chapter-18").glob("18.13-*"))
raw=p.read_bytes();print("source SHA256",hashlib.sha256(raw).hexdigest())
e={"__name__":"review"};exec(compile(re.findall(r"~~~python\n(.*?)\n~~~",raw.decode(),re.S)[0],str(p),"exec"),e)
def stats(vals):
    s=e["RunningStats"]()
    for x in vals:s.update(x)
    return s
def sqrt(q):
    with localcontext() as c:
        c.prec=100
        return float((Decimal(q.numerator)/Decimal(q.denominator)).sqrt())
def se(vals):
    s=stats(vals);q=F(s.m2)/((s.count-1)*s.count)
    assert s.standard_error()==sqrt(q),(s.standard_error(),sqrt(q),s.m2)
def variance_underflow():
    s=stats([0.,4e-162]+[0.]*30)
    assert s.m2>0 and float(F(s.m2)/(s.count-1))==0
    try:s.sample_variance()
    except ValueError:return
    raise AssertionError("nonzero variance silently rounded to zero")
tests=[("ordinary SE",lambda:se([80,100,120])),
("tiny SE",lambda:se([0.,4e-162]+[0.]*30)),
("variance underflow",variance_underflow),
("constant",lambda:se([100]*5))]
fail=0
for name,fn in tests:
    try:fn()
    except Exception as exc:fail+=1;print("FAIL",name,repr(exc))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
