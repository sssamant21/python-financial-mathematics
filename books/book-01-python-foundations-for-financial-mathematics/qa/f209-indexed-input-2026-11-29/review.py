"""Supplemental bounded, explicitly indexed input contract for the exact 20.8 fence."""
from pathlib import Path
from fractions import Fraction as F
from itertools import islice, permutations
import hashlib, math, re
from collections.abc import Mapping, Set
p=Path(__file__).resolve().parents[2]/"chapter-20/20.08-input-validation.md"
raw=p.read_bytes(); print("source SHA256",hashlib.sha256(raw).hexdigest())
env={"__name__":"review_source"}
exec(compile(re.findall(r"~~~python\n(.*?)\n~~~",raw.decode(),re.S)[0],str(p),"exec"),env)
def ordered(records,limit=10):
    if type(limit) is not int or not 1<=limit<=100:
        raise ValueError("fixture limit")
    if isinstance(records,(Mapping,Set,str,bytes,bytearray,memoryview)):
        raise ValueError("explicit period records required")
    rows=list(islice(iter(records),limit+1))
    if not rows or len(rows)>limit:raise ValueError("record count")
    amounts={}
    for row in rows:
        if type(row) is not tuple or len(row)!=2:raise ValueError("period pair")
        t,c=row
        if type(t) is not int or not 0<=t<limit or t in amounts:raise ValueError("period index")
        amounts[t]=c
    if set(amounts)!=set(range(len(rows))):raise ValueError("period gap")
    return env["validate_cashflows"]([amounts[t] for t in range(len(rows))])
cases=0
for rows in permutations(((0,-100),(1,20),(2,110))):
    for rate in (-.05,0,.1):
        amounts=ordered(iter(rows)); assert amounts==[-100,20,110]
        expected=sum(F(c)/(1+F(rate))**t for t,c in enumerate((-100,20,110)))
        assert math.isclose(env["npv"](amounts,rate),float(expected),abs_tol=1e-10,rel_tol=0)
        cases+=1
for rows in [[],[(0,1),(0,2)],[(0,1),(2,3)],[(1,3)],[(True,3)],[(0.0,3)],[(-1,3)],[(10,3)],{0:3},{(0,3)},[(0,float("nan"))],[(0,True)],[(0,3,4)]]:
    try:ordered(rows)
    except (ValueError,TypeError):cases+=1
    else:raise AssertionError(rows)
seen=[]
def over():
    for i in range(1000):
        seen.append(i);yield (i,1)
try:ordered(over(),3)
except ValueError:assert seen==[0,1,2,3];cases+=1
else:raise AssertionError("overflow")
assert ordered([(0,-100),(1,110)],2)==[-100,110];cases+=1
error=RuntimeError("upstream")
def broken():
    yield (0,-100)
    raise error
try:ordered(broken())
except RuntimeError as e:assert e is error;cases+=1
else:raise AssertionError("exception")
print("PASS",cases,"cases; order permutations, bounded over-read, rejection and source NPV")
