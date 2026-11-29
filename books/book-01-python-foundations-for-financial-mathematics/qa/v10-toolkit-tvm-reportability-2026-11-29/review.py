from pathlib import Path
from fractions import Fraction as F
import re,hashlib,types,sys,math
p=next((Path(__file__).resolve().parents[2]/"chapter-21").glob("21.05-*"))
raw=p.read_bytes();print("source SHA256",hashlib.sha256(raw).hexdigest())
m=types.ModuleType("tvm");sys.modules[m.__name__]=m;exec(compile(re.findall(r"```python\n(.*?)```",raw.decode(),re.S)[0],str(p),"exec"),m.__dict__)
def check(fn,amount,rate,n,sign):
    exact=F(amount)*(1+F(rate))**(sign*n) if amount else F(0)
    got=fn(amount,rate,n);assert got==float(exact),(got,float(exact))
def reject(fn,*args):
    try:fn(*args)
    except ValueError:return
    raise AssertionError("unreportable nonzero accepted")
tests=[("FV ordinary",lambda:check(m.future_value,100.,.1,2,1)),("PV ordinary",lambda:check(m.present_value,121.,.1,2,-1)),("FV small positive rate",lambda:check(m.future_value,1.,2**-53,10000,1)),("PV small positive rate",lambda:check(m.present_value,1.,2**-53,10000,-1)),("FV underflow",lambda:reject(m.future_value,5e-324,-.5,1)),("PV underflow",lambda:reject(m.present_value,5e-324,1.,1)),("FV true overflow",lambda:reject(m.future_value,1e308,1.,1)),("PV true overflow",lambda:reject(m.present_value,1e308,-.5,1)),("zero amount",lambda:check(m.future_value,0.,1e308,10000,1)),("zero periods",lambda:check(m.present_value,1e308,.1,0,-1)),("one period alias",lambda:assert_equal(m.present_value_one_period(110.,.1),float(F(110.)/(1+F(.1)))))]
def assert_equal(a,b):assert a==b,(a,b)
fail=0
for name,fn in tests:
    try:fn()
    except Exception as e:fail+=1;print("FAIL",name,repr(e))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
