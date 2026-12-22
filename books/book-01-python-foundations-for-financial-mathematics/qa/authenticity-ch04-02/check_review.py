"""Execute exact Section 4.2 source and scoped independent list checks."""
from decimal import Decimal, Context, ROUND_DOWN, getcontext, localcontext
import hashlib
from contextlib import redirect_stdout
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
    if ok: passed+=1
    else: failed+=1
    print("PASS" if ok else "FAIL",label)
def expect(label,exception,fn):
    try: fn()
    except exception: check(label,True)
    except Exception as e: print("unexpected",type(e).__name__);check(label,False)
    else: print("unexpected acceptance");check(label,False)
check("eight exact Python listings",len(blocks)==8)
for i,code in enumerate(blocks,1):
    compile(code,f"listing {i}","exec")
    print("FENCE",i,hashlib.sha256(code.encode()).hexdigest())
    check(f"listing {i} compiles",True)
ns={}
for i,b in enumerate(blocks[:-1],1):
    exec(compile(b,f"intro {i}","exec"),ns)
    check(f"intro {i} executed in documented order",True)
check("cash flow period mapping",ns["cash_flows"]==list(map(Decimal,("-1000","400","400","400"))) and ns["observed_periods"]==[0,1,2,3])
check("future slice fresh list",ns["future_receipts"] is not ns["cash_flows"])
check("source receipt list untouched by revised list edits",ns["receipts"]==list(map(Decimal,("50","100","200","300","400"))) and ns["revised"]==list(map(Decimal,("100","300"))))
check("aliases and copies",ns["alias"] is ns["source"] and ns["copied"] is not ns["source"] and len(ns["source"])==3 and len(ns["copied"])==2)

lab=types.ModuleType("lists_lab")
out=io.StringIO()
with redirect_stdout(out): exec(compile(blocks[-1],"lists_lab.py","exec"),lab.__dict__)
check("silent import",out.getvalue()=="")
select=lab.positive_cash_flows
loader=unittest.TestLoader()
def native(suite,label):
    sink=io.StringIO()
    res=unittest.TextTestRunner(stream=sink,verbosity=2).run(suite)
    check(label,res.wasSuccessful() and not res.skipped)
    if not res.wasSuccessful():print(sink.getvalue())
native(loader.loadTestsFromTestCase(lab.TestFinancialLists),"native six methods together")
for method in loader.getTestCaseNames(lab.TestFinancialLists):
    native(lab.TestFinancialLists(method),"native alone: "+method)

# Independent sign/magnitude oracle: exact finite Decimal tuple sign and digits,
# not the implementation's comparison. Retain object identity and order.
for literals in ([],["0","-0"],["-1000","400","0","400","100"],
                 ["1e-10000","-1e10000","1e10000","-0.00","0.00","0.001"],
                 ["0.01","0.010","0.01"]):
    vals=list(map(Decimal,literals));before=tuple(map(id,vals))
    result=select(vals)
    want=[v for v in vals if v.as_tuple().sign==0 and any(v.as_tuple().digits)]
    check(f"selected identities {literals}",list(map(id,result))==list(map(id,want)))
    check(f"fresh output and unchanged source {literals}",type(result) is list and result is not vals and tuple(map(id,vals))==before)
    result.append(Decimal("999"))
    check(f"source unaffected by output append {literals}",tuple(map(id,vals))==before)
for invalid in (None, (), "100", {"amount":Decimal("10")}, iter([Decimal("1")])):
    expect("wrong container "+type(invalid).__name__,TypeError,lambda x=invalid:select(x))
class PlainList(list): pass
class HidingList(list):
    calls=0
    def __iter__(self):
        self.calls+=1
        return iter([Decimal("10")])
class MutatingList(list):
    calls=0
    def __iter__(self):
        self.calls+=1
        self.append(Decimal("999"))
        return super().__iter__()
plain=PlainList([Decimal("1")])
hidden=HidingList([Decimal("1"),"invalid"])
mutating=MutatingList([Decimal("1")])
expect("plain subclass",TypeError,lambda:select(plain))
expect("subclass concealing invalid later value",TypeError,lambda:select(hidden))
check("custom iterator not invoked",hidden.calls==0)
expect("mutating subclass",TypeError,lambda:select(mutating))
check("mutating iterator not invoked and list unmodified",mutating.calls==0 and len(mutating)==1)
class DecimalSubclass(Decimal): pass
for invalid in ("100",100,100.0,True,None,DecimalSubclass("1"),[Decimal("1")]):
    vals=[Decimal("1"),invalid];before=tuple(map(id,vals))
    expect("late wrong item "+type(invalid).__name__,TypeError,lambda v=vals:select(v))
    check("input unchanged after type failure "+type(invalid).__name__,tuple(map(id,vals))==before)
for lit in ("NaN","sNaN","Infinity","-Infinity"):
    vals=[Decimal("1"),Decimal(lit)];before=tuple(map(id,vals))
    expect("late nonfinite "+lit,ValueError,lambda v=vals:select(v))
    check("input unchanged after domain failure "+lit,tuple(map(id,vals))==before)
def state(c): return(c.prec,c.rounding,c.Emin,c.Emax,c.capitals,c.clamp,dict(c.flags),dict(c.traps))
policy=Context(prec=2,rounding=ROUND_DOWN,Emin=-2,Emax=2,clamp=1)
for signal in policy.traps:policy.traps[signal]=True
for signal in policy.flags:policy.flags[signal]=True
with localcontext(policy) as c:
    snap=state(c)
    native(loader.loadTestsFromTestCase(lab.TestFinancialLists),"native methods hostile context")
    for literal in ("1e10000","1e-10000","-0.00","-1e10000","0","0.001"):
        v=Decimal(literal);result=select([v]);want=v.as_tuple().sign==0 and any(v.as_tuple().digits)
        check("hostile same exact sign "+literal,(len(result)==1 and result[0] is v) if want else not result)
        check("unchanged context "+literal,getcontext() is c and state(c)==snap)
    for literal in ("NaN","sNaN","Infinity","-Infinity"):
        expect("hostile rejects "+literal,ValueError,lambda l=literal:select([Decimal("1"),Decimal(l)]))
        check("unchanged context on error "+literal,getcontext() is c and state(c)==snap)

# Supplemental exercise answers; not new primary public API.
flows=list(map(Decimal,("-1000","100","100","200","300")))
check("E1 mapping",list(enumerate(flows))==list(zip(range(5),flows)) and len(flows)==5)
check("E2 two future receipts",flows[1:3]==[Decimal("100"),Decimal("100")])
a=[];b=[];items=[Decimal("1"),Decimal("2")]
a.append(items);b.extend(items)
check("E3 append nested vs extend flat",a==[items] and a[0] is items and b==items and b is not items)
equal=[Decimal("100.00"),Decimal("100.0")]
first,second=equal;equal.remove(Decimal("100"))
check("E4 remove deletes first equal amount",len(equal)==1 and equal[0] is second and equal[0] is not first)
expect("E5 empty pop",IndexError,lambda:[].pop())
original=[Decimal("1")];alias=original;copy=original.copy();alias.append(Decimal("2"))
check("E6 alias append not copied",alias is original and len(original)==2 and len(copy)==1)
nested=[{"amount":Decimal("1")}];clone=nested.copy();clone[0]["amount"]=Decimal("2")
check("E7 nested dictionary shared",clone[0] is nested[0] and nested[0]["amount"]==Decimal("2"))
rep=[nested[0]]*3;rep[2]["amount"]=Decimal("3")
check("repetition shares object",all(r is nested[0] and r["amount"]==Decimal("3") for r in rep))
def indexed_positive(values:object)->list[tuple[int,Decimal]]:
    """Original index/amount, exact list and exact finite Decimals."""
    if type(values) is not list:raise TypeError("exact list required")
    result=[]
    for i,value in enumerate(values):
        if type(value) is not Decimal:raise TypeError("exact Decimal required")
        if not value.is_finite():raise ValueError("finite amount required")
        if value>0:result.append((i,value))
    return result
flows=list(map(Decimal,("-1000","400","0","400","100")))
check("E8 first, third, fourth original indexes",indexed_positive(flows)==[(1,Decimal("400")),(3,Decimal("400")),(4,Decimal("100"))])
check("E8 empty",indexed_positive([])==[])
expect("E8 later wrong value",TypeError,lambda:indexed_positive([Decimal("1"),"bad"]))
expect("E8 later nonfinite",ValueError,lambda:indexed_positive([Decimal("1"),Decimal("Infinity")]))
check("E9 filtering loses model timing",list(enumerate(select(flows)))!=indexed_positive(flows))
print(f"TOTAL {passed}/{passed+failed}, failures={failed}")
sys.exit(bool(failed))
