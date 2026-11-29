from pathlib import Path
from fractions import Fraction as F
import hashlib,re,types,sys,math
base=Path(__file__).resolve().parents[2]/"chapter-21"
def load(section,name):
    p=next(base.glob(section+"-*"));raw=p.read_bytes();print(section,"SHA256",hashlib.sha256(raw).hexdigest())
    code=re.findall(r"```python\n(.*?)```",raw.decode(),re.S)[0];m=types.ModuleType(name);sys.modules[name]=m;exec(compile(code,str(p),"exec"),m.__dict__);return m
pkg=types.ModuleType("financial_toolkit");pkg.__path__=[];sys.modules[pkg.__name__]=pkg
load("21.05","financial_toolkit.time_value");m=load("21.06","financial_toolkit.cashflows")
def check(flows,rate):
    exact=sum(F(c)/(1+F(rate))**t for t,c in enumerate(flows));got=m.net_present_value(flows,rate);assert got==float(exact),(got,float(exact))
def reject(flows,rate):
    try:m.net_present_value(flows,rate)
    except ValueError:return
    raise AssertionError("unreportable NPV accepted")
tests=[("ordinary",lambda:check([-100.,60.,60.],.1)),("overflowing sum cancellation",lambda:check([1e308,1e308,-1e308],0.)),("overflowing discounted terms cancel",lambda:check([0.,1e308,-5e307],-.5)),("represented residual",lambda:check([1.,-1.1],.1)),("nonzero final underflow",lambda:reject([0.,5e-324],1.)),("true final overflow",lambda:reject([1e308,1e308],0.)),("zero",lambda:check([1.,-1.],0.)),("maximum count",lambda:check([1.]*1001,0.))]
fail=0
for name,fn in tests:
    try:fn()
    except Exception as exc:fail+=1;print("FAIL",name,repr(exc))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
