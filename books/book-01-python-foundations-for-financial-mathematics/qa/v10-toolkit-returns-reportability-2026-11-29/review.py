from pathlib import Path
from fractions import Fraction as F
import re,hashlib,types,sys,math
p=next((Path(__file__).resolve().parents[2]/"chapter-21").glob("21.09-*"))
raw=p.read_bytes();print("source SHA256",hashlib.sha256(raw).hexdigest())
m=types.ModuleType("returns");sys.modules[m.__name__]=m;exec(compile(re.findall(r"```python\n(.*?)```",raw.decode(),re.S)[0],str(p),"exec"),m.__dict__)
def simple(a,b):
    exact=(F(b)-F(a))/F(a);actual=m.simple_price_return(a,b);assert actual==float(exact),(actual,float(exact))
def linked(rs):
    exact=math.prod(1+F(r) for r in rs)-1;actual=m.linked_return(rs);assert actual==float(exact),(actual,float(exact))
def reject(fn,*args):
    try:fn(*args)
    except ValueError:return
    raise AssertionError("unreportable return accepted")
tests=[("simple ordinary",lambda:simple(100.,110.)),("simple close price",lambda:simple(1e16,math.nextafter(1e16,math.inf))),("simple false total loss",lambda:reject(m.simple_price_return,1e308,1e-308)),("true total loss",lambda:simple(100.,0.)),("linked ordinary",lambda:linked([.1,-.1])),("linked tiny rate",lambda:linked([2**-53])),("linked overflow before loss",lambda:linked([1e308,1e10,-1.])),("linked reportable cancellation",lambda:linked([1e308,1e308]+[math.nextafter(-1.,0.)]*20)),("linked false total loss",lambda:reject(m.linked_return,[math.nextafter(-1.,0.)]*2)),("linked final underflow",lambda:reject(m.linked_return,[5e-324,-5e-324])),("true overflow",lambda:reject(m.linked_return,[1e308,1e308])),("zero return",lambda:linked([0.,0.]))]
fail=0
for name,fn in tests:
    try:fn()
    except Exception as e:fail+=1;print("FAIL",name,repr(e))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
