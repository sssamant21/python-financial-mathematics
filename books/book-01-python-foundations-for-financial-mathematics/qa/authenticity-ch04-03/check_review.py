"""Exact source execution and independent Section 4.3 boundary probes."""
from decimal import Decimal, Context, ROUND_DOWN, Inexact, getcontext, localcontext
from fractions import Fraction
from collections.abc import Hashable
from contextlib import redirect_stdout
import hashlib
import io
from pathlib import Path
import re
import sys
import types
import unittest

source=Path(sys.argv[1]).read_text()
blocks=re.findall(r"(?ms)^\x60\x60\x60python[^\n]*\n(.*?)^\x60\x60\x60[ \t]*$",source)
passed=failed=0
def check(label,ok):
    global passed,failed
    if ok:passed+=1
    else:failed+=1
    print("PASS" if ok else "FAIL",label)
def expect(label,exception,fn):
    try:fn()
    except exception:check(label,True)
    except Exception as err:print("unexpected",type(err).__name__);check(label,False)
    else:print("unexpected acceptance");check(label,False)
check("six exact Python listings",len(blocks)==6)
for i,code in enumerate(blocks,1):
    compile(code,f"listing {i}","exec")
    print("FENCE",i,hashlib.sha256(code.encode()).hexdigest())
    check(f"listing {i} compiles",True)
ns={}
with localcontext(Context(prec=28)):
    for i,code in enumerate(blocks[:-1],1):
        exec(compile(code,f"intro {i}","exec"),ns)
        check(f"intro {i} executes sequentially",True)
check("empty and singleton vs grouping",ns["empty"]==() and ns["single"]==(Decimal("100"),) and type(ns["grouped_amount"]) is Decimal)
check("unpacked and repacked",ns["period"]==2 and ns["amount"]==Decimal("400") and ns["repacked"]==ns["flow"])
check("mutable child retained",ns["record"][1] is ns["notes"] and ns["notes"]==["scheduled","reviewed"])
for initial,ending in [("1000","1100"),("1000","900"),("1000","1000"),("10.25","10.125")]:
    with localcontext(Context(prec=28)):
        e,g=ns["amount_and_gain"](Decimal(initial),Decimal(ending))
    check(f"independent gain {initial} {ending}",Fraction(e)==Fraction(ending) and Fraction(g)==Fraction(ending)-Fraction(initial))
with localcontext(Context(prec=2,rounding=ROUND_DOWN)) as c:
    e,g=ns["amount_and_gain"](Decimal("1000"),Decimal("1123.456"))
    check("gain intentionally follows active arithmetic precision",g==Decimal("120") and e==Decimal("1123.456") and c.flags[Inexact])
lab=types.ModuleType("tuples_lab")
out=io.StringIO()
with redirect_stdout(out):exec(compile(blocks[-1],"tuples_lab.py","exec"),lab.__dict__)
check("silent import",out.getvalue()=="")
select=lab.positive_period_flows
loader=unittest.TestLoader()
def native(suite,label):
    stream=io.StringIO()
    res=unittest.TextTestRunner(stream=stream,verbosity=2).run(suite)
    check(label,res.wasSuccessful() and not res.skipped)
    if not res.wasSuccessful():print(stream.getvalue())
native(loader.loadTestsFromTestCase(lab.TestFinancialTuples),"native six methods together")
for name in loader.getTestCaseNames(lab.TestFinancialTuples):
    native(lab.TestFinancialTuples(name),"native alone: "+name)
# Independent classification by Decimal coefficient and sign, with amount identity.
for specs in ([],[(0,"0"),(1000,"-0.00")],
              [(0,"-1000"),(3,"400"),(1,"0"),(3,"400.0"),(7,"100")],
              [(1000,"1e-10000"),(0,"1e10000"),(1000,"-1e10000"),(0,"-0.000")]):
    src=[(n,Decimal(v)) for n,v in specs];before=tuple(map(id,src))
    want=[(n,id(v)) for n,v in src if not v.as_tuple().sign and any(v.as_tuple().digits)]
    selected=select(src)
    check("order, periods and immutable amount identities "+str(specs),[(n,id(v)) for n,v in selected]==want)
    check("fresh exact output "+str(specs),type(selected) is list and selected is not src and all(type(r) is tuple for r in selected))
    selected.append((1000,Decimal("9")))
    check("source unaffected "+str(specs),tuple(map(id,src))==before)
for invalid in [None,(),((1,Decimal("1")),),"text",{"entry":(1,Decimal("1"))}]:
    expect("wrong container "+type(invalid).__name__,TypeError,lambda v=invalid:select(v))
for invalid in [[],[1,Decimal("1")],None,"text"]:
    expect("wrong entry "+type(invalid).__name__,TypeError,lambda v=invalid:select([(1,Decimal("1")),v]))
for invalid in [(),(1,),(1,Decimal("1"),"USD")]:
    expect("wrong tuple shape "+str(len(invalid)),ValueError,lambda v=invalid:select([(1,Decimal("1")),v]))
class IntSubclass(int):pass
class DecimalSubclass(Decimal):pass
for invalid in [True,False,1.0,"1",None,IntSubclass(1)]:
    expect("period type "+type(invalid).__name__,TypeError,lambda v=invalid:select([(v,Decimal("1"))]))
for invalid in [-1,1001,10**12]:
    expect("period domain "+str(invalid),ValueError,lambda v=invalid:select([(v,Decimal("0"))]))
for invalid in ["1",1,1.0,True,None,DecimalSubclass("1")]:
    expect("amount type "+type(invalid).__name__,TypeError,lambda v=invalid:select([(1,v)]))
for literal in ("NaN","sNaN","Infinity","-Infinity"):
    prior=(1,Decimal("1"))
    src=[prior,(2,Decimal(literal))];before=tuple(map(id,src))
    expect("later nonfinite "+literal,ValueError,lambda s=src:select(s))
    check("nonfinite error leaves source "+literal,tuple(map(id,src))==before)
class PlainList(list):pass
class PlainTuple(tuple):pass
class ConcealingList(list):
    calls=0
    def __iter__(self):
        self.calls+=1
        return iter([(2,Decimal("123"))])
class ConcealingTuple(tuple):
    calls=0
    def __iter__(self):
        self.calls+=1
        return iter((9,Decimal("999")))
class LyingLength(tuple):
    length_calls=iter_calls=0
    def __len__(self):
        self.length_calls+=1
        return 2
    def __iter__(self):
        self.iter_calls+=1
        return iter((2,Decimal("999")))
class MutatingList(list):
    calls=0
    def __iter__(self):
        self.calls+=1
        self.append((1000,Decimal("999")))
        return super().__iter__()
expect("plain list subclass",TypeError,lambda:select(PlainList([(1,Decimal("1"))])))
expect("plain tuple subclass",TypeError,lambda:select([PlainTuple((1,Decimal("1")))]))
hidden=ConcealingList([(1,Decimal("1")),"invalid"])
expect("list hides invalid later entry",TypeError,lambda:select(hidden))
check("hidden list iterator not called",hidden.calls==0)
mutating=MutatingList([(1,Decimal("1"))])
expect("list mutating iterator",TypeError,lambda:select(mutating))
check("mutating list untouched",mutating.calls==0 and len(mutating)==1)
entry=ConcealingTuple((1001,"invalid"))
expect("tuple hides invalid period and amount",TypeError,lambda:select([entry]))
check("hidden tuple iterator not called",entry.calls==0)
wrong=LyingLength((1,Decimal("1"),"USD"))
expect("tuple overrides shape and unpacking",TypeError,lambda:select([wrong]))
check("tuple shape and iterator not invoked",wrong.length_calls==0 and wrong.iter_calls==0)
def state(c):return(c.prec,c.rounding,c.Emin,c.Emax,c.capitals,c.clamp,dict(c.flags),dict(c.traps))
policy=Context(prec=2,rounding=ROUND_DOWN,Emin=-2,Emax=2,clamp=1)
for sig in policy.traps:policy.traps[sig]=True
for sig in policy.flags:policy.flags[sig]=True
with localcontext(policy) as c:
    snap=state(c)
    native(loader.loadTestsFromTestCase(lab.TestFinancialTuples),"six native methods hostile context")
    for literal in ("1e10000","1e-10000","-0","-1e10000","0","0.001"):
        value=Decimal(literal);src=[(1000,value)];got=select(src)
        want=not value.as_tuple().sign and any(value.as_tuple().digits)
        check("hostile exact classification "+literal,(len(got)==1 and got[0][0]==1000 and got[0][1] is value) if want else not got)
        check("hostile state success "+literal,getcontext() is c and state(c)==snap)
    for literal in ("NaN","sNaN","Infinity","-Infinity"):
        expect("hostile rejects "+literal,ValueError,lambda l=literal:select([(0,Decimal("1")),(1000,Decimal(l))]))
        check("hostile error state "+literal,getcontext() is c and state(c)==snap)
# Supplemental exercise checks, not new native methods or public API.
check("E1 tuple construction",type(()) is tuple and type((Decimal("100"),)) is tuple and type((Decimal("100"))) is Decimal)
period,amount=(3,Decimal("400"))
check("E2 original period unpack",period==3 and amount==Decimal("400"))
def unpack_two(x):
    a,b=x
    return a,b
expect("E3 wrong arity missing",ValueError,lambda:unpack_two((1,)))
expect("E3 wrong arity extra",ValueError,lambda:unpack_two((1,2,3)))
def try_replace(x):
    x[0]=2
old=(1,Decimal("100"));alias=old;rebound=(2,Decimal("100"))
expect("E4 tuple item assignment fails",TypeError,lambda:try_replace(old))
check("E4 rebinding unaffected alias",alias is old and rebound[0]==2 and alias[0]==1)
check("E5 period upper boundary",select([(1000,Decimal("1"))])==[(1000,Decimal("1"))])
dup=[(3,Decimal("400")),(3,Decimal("400"))]
check("E6 duplicates retained",select(dup)==dup and len(select(dup))==2)
immutable=(Decimal("1"),Decimal("2"));nested=({"amount":Decimal("1")},)
nested[0]["amount"]=Decimal("2")
check("E7 nested mutable record",nested[0]["amount"]==Decimal("2") and immutable[0]==Decimal("1"))
check("E7 scalar tuple usable as dictionary key",{immutable:1}[immutable]==1)
expect("E7 dictionary child is unhashable",TypeError,lambda:hash(nested))
expect("tuple with list is unhashable",TypeError,lambda:hash(([],)))
check("compound ID lookup",{("ACCOUNT-A","USD"):1}[("ACCOUNT-A","USD")]==1)
check("equal finite decimal tuples equal and hash equal",(1,Decimal("1.00"))==(1,Decimal("1")) and hash((1,Decimal("1.00")))==hash((1,Decimal("1"))))
flows=[(0,Decimal("-1000")),(3,Decimal("400")),(1,Decimal("0")),(3,Decimal("400")),(7,Decimal("100"))]
selected=select(flows)
check("E9 selected periods stay 3,3,7",list(n for n,_ in selected)==[3,3,7])
check("E9 renumbering cannot recover original periods",list(enumerate(a for _,a in selected))!=selected)
print(f"TOTAL {passed}/{passed+failed}, failures={failed}")
sys.exit(bool(failed))
