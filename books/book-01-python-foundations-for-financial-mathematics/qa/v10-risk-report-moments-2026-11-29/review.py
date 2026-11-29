from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext,Context
import math,re,hashlib
p=next((Path(__file__).resolve().parents[2]/"chapter-18").glob("18.14-*"))
raw=p.read_bytes();print("source SHA256",hashlib.sha256(raw).hexdigest())
e={"__name__":"review"};exec(compile(re.findall(r"~~~python\n(.*?)\n~~~",raw.decode(),re.S)[0],str(p),"exec"),e)
report=e["report"]
def reject(values):
    try:report(values,100,.75)
    except ValueError:return
    raise AssertionError("unreportable required moment accepted")
def oracle(values):
    vals=list(map(F,values));n=len(vals);mean=sum(vals)/n
    # Raw second-moment oracle differs from centered implementation.
    variance=(sum(x*x for x in vals)-sum(vals)**2/n)/(n-1)
    with localcontext(Context(prec=200,Emin=-999999,Emax=999999)):
        def root(x):return float((Decimal(x.numerator)/Decimal(x.denominator)).sqrt())
        want=(float(mean),root(variance),root(variance/n))
    got=report(values,100,.75)
    actual=tuple(got[k] for k in ("mean_terminal","sample_sd","standard_error_mean"))
    assert actual==want,(actual,want)
tests=[("ordinary",lambda:oracle([80,100,120])),
       ("large variance finite SD",lambda:oracle([0.,1e308])),
       ("small nonzero mean underflow",lambda:reject([0.,5e-324])),
       ("SE exact midpoint underflow",lambda:reject([5e-324,1e-323])),
       ("small sample SE underflow",lambda:reject([5e-324,5e-324,1e-323])),
       ("constant subnormal",lambda:oracle([5e-324,5e-324])),
       ("rounded mean cancellation",lambda:oracle([1e16,math.nextafter(1e16,math.inf)]))]
fail=0
for name,fn in tests:
    try:fn()
    except Exception as exc:fail+=1;print("FAIL",name,repr(exc))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
