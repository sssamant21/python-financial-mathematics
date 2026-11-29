from pathlib import Path
from fractions import Fraction as F
import re,hashlib,types,sys,math
p=Path(__file__).resolve().parents[2]/"chapter-21/21.12-simulation-module.md"
if not p.exists():p=next(p.parent.glob("21.12-*"))
raw=p.read_bytes(); print("source SHA256",hashlib.sha256(raw).hexdigest())
fences=re.findall(r"```python\n(.*?)```",raw.decode(),re.S)
code=next(x for x in fences if "def simulate_two_outcome(" in x)
m=types.ModuleType("simulation");sys.modules[m.__name__]=m;exec(compile(code,str(p),"exec"),m.__dict__)
sim=m.simulate_two_outcome
def endpoint(initial,r):
    expected=float(F(initial)*(1+F(r)))
    assert sim(initial,r,0.,1.,2,1).terminal_values==(expected,)*2
def rejects(*args):
    calls=[];old=m.random.Random
    def rng(*a):
        calls.append(a);return old(*a)
    m.random.Random=rng
    try:
        try:sim(*args)
        except ValueError:assert calls==[],calls
        else:raise AssertionError("unsupported model accepted")
    finally:m.random.Random=old
tests=[("exact normal",lambda:endpoint(100.,.1)),("exact large",lambda:endpoint(1e308,-.5)),("total loss",lambda:endpoint(100.,-1.)),("nonzero underflow",lambda:rejects(5e-324,-.75,0.,1.,2,1)),("positive-probability rare overflow",lambda:rejects(1e308,1.,0.,1e-10,2,1)),("selected overflow before draws",lambda:rejects(1e308,1.,0.,1.,2,1)),("zero probability overflow ignored",lambda:assert_equal(sim(1e308,1.,0.,0.,2,1).terminal_values,(1e308,)*2)),("zero probability underflow ignored",lambda:assert_equal(sim(5e-324,-.75,0.,0.,2,1).terminal_values,(5e-324,)*2)),("seed replay",lambda:assert_equal(sim(100.,.1,-.1,.5,20,42),sim(100.,.1,-.1,.5,20,42)))]
def assert_equal(a,b):assert a==b,(a,b)
fail=0
for name,f in tests:
    try:f()
    except Exception as exc:fail+=1;print("FAIL",name,repr(exc))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
