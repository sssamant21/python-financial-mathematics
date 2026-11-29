from pathlib import Path
from fractions import Fraction as F
import re,hashlib,types,sys,math
p=next((Path(__file__).resolve().parents[2]/"chapter-21").glob("21.11-*"))
raw=p.read_bytes();print("source SHA256",hashlib.sha256(raw).hexdigest())
code=next(x for x in re.findall(r"```python\n(.*?)```",raw.decode(),re.S) if "def summarize_sample(" in x)
m=types.ModuleType("stats");sys.modules[m.__name__]=m;exec(compile(code,str(p),"exec"),m.__dict__)
def check(xs):
    vals=list(map(F,xs));mean=sum(vals)/len(vals);var=sum((v-mean)**2 for v in vals)/(len(vals)-1)
    s=m.summarize_sample(xs);assert s.mean==float(mean),(s.mean,float(mean));assert s.sample_variance==float(var),(s.sample_variance,float(var))
    assert s.sample_stddev==math.sqrt(float(var))
def reject(xs):
    try:m.summarize_sample(xs)
    except ValueError:return
    raise AssertionError("unreportable field accepted")
tests=[("ordinary",lambda:check([1.,2.,3.])),("finite mean with overflowing sum",lambda:check([1e308,1e308])),("finite variance with overflowing square sum",lambda:check([-1e154,1e154,-1e154,1e154])),("rounded-mean residual",lambda:check([1e16,math.nextafter(1e16,math.inf)])),("nonzero variance underflow",lambda:reject([0.,1e-200])),("nonzero mean underflow",lambda:reject([0.,5e-324])),("true variance overflow",lambda:reject([-1e308,1e308])),("true zero",lambda:check([0.,0.]))]
fail=0
for name,fn in tests:
    try:fn()
    except Exception as e:fail+=1;print("FAIL",name,repr(e))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
