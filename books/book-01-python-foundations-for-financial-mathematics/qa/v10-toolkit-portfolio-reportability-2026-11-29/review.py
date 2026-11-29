from pathlib import Path
from fractions import Fraction as F
import re,hashlib,types,sys,math
p=next((Path(__file__).resolve().parents[2]/"chapter-21").glob("21.10-*"))
raw=p.read_bytes(); print("source SHA256",hashlib.sha256(raw).hexdigest())
code=next(x for x in re.findall(r"```python\n(.*?)```",raw.decode(),re.S) if "def portfolio_return(" in x)
m=types.ModuleType("portfolio");sys.modules[m.__name__]=m;exec(compile(code,str(p),"exec"),m.__dict__)
def check(w,r):
    exact=sum(F(x)*F(y) for x,y in zip(w,r));got=m.portfolio_return(w,r);assert got==float(exact),(got,float(exact))
def reject(w,r):
    try:m.portfolio_return(w,r)
    except ValueError:return
    raise AssertionError("unreportable or out-of-policy input accepted")
out=[.5,math.nextafter(.499999999999,0.)]
assert abs(sum(map(F,out))-1)>F(1e-12)
tests=[("ordinary",lambda:check([.6,.4],[.1,-.05])),("subnormal aggregate",lambda:check([.5,.5],[5e-324,5e-324])),("nonzero final underflow",lambda:reject([.25,.75],[5e-324,0.])),("exact tolerance boundary accepted",lambda:check([1.,1e-12],[.1,0.])),("exact tolerance outside rejected",lambda:reject(out,[.1,.1])),("true zero",lambda:check([.5,.5],[.1,-.1])),("large valid",lambda:check([.5,.5],[1e308,1e308]))]
fail=0
for name,fn in tests:
    try:fn()
    except Exception as e:fail+=1;print("FAIL",name,repr(e))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
