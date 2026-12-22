"""Exact Section 4.4 execution and supplemental dictionary boundary probes."""
from decimal import Decimal, Context, ROUND_DOWN, getcontext, localcontext
from contextlib import redirect_stdout
import hashlib
import io
from pathlib import Path
import re
import sys
import types
from collections import UserDict
from collections.abc import Mapping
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
    compile(code,f"section listing {i}","exec")
    print("FENCE",i,hashlib.sha256(code.encode()).hexdigest())
    check(f"listing {i} compiles",True)
ns={}
for i,code in enumerate(blocks[:-1],1):
    exec(compile(code,f"intro {i}","exec"),ns)
    check(f"intro {i} executes in sequence",True)
check("original compact payment untouched",ns["payment"]=={"payment_id":"P001","amount":Decimal("100"),"currency":"USD"})
check("revised demonstration isolated",ns["revised"]=={"payment_id":"P001","amount":Decimal("125")})
check("removed reference correct",ns["removed_reference"]=="invoice-01")
check("items insertion order",ns["field_names"]==["payment_id","amount","currency"])

lab=types.ModuleType("dictionaries_lab")
out=io.StringIO()
with redirect_stdout(out):exec(compile(blocks[-1],"dictionaries_lab.py","exec"),lab.__dict__)
check("silent lab import",not out.getvalue())
index,sample=lab.index_payments,lab.sample_payment
loader=unittest.TestLoader()
def native(suite,label):
    stream=io.StringIO()
    res=unittest.TextTestRunner(stream=stream,verbosity=2).run(suite)
    check(label,res.wasSuccessful() and not res.skipped)
    if not res.wasSuccessful():print(stream.getvalue())
native(loader.loadTestsFromTestCase(lab.TestPaymentIndex),"native six methods together")
for method in loader.getTestCaseNames(lab.TestPaymentIndex):
    native(lab.TestPaymentIndex(method),"native alone: "+method)
def record(id="P001",amount="100",currency="USD"):
    return {"payment_id":id,"amount":Decimal(amount),"currency":currency}
def copy_change(field,value):
    r=sample();r[field]=value;return r
def fingerprint(d):
    return tuple((id(k),id(v)) for k,v in d.items())
for specs in ([],[("P002","-25","EUR"),("P001","100","USD")],
              [("P001","0","USD"),("p001","-0.000","EUR"),(" P001 ","1e10000","USD"),
               ("P003","1e-10000","EUR"),("P004","-1e10000","USD")]):
    source=[record(*s) for s in specs];before=[fingerprint(r) for r in source]
    got=index(source)
    check("expected IDs and order "+str(specs),list(got)==[x[0] for x in specs])
    check("all exact field values and original identities "+str(specs),all(type(got[r["payment_id"]]) is dict and got[r["payment_id"]] is not r and got[r["payment_id"]]==r and all(got[r["payment_id"]][k] is r[k] for k in r) for r in source))
    check("exact outer dictionary "+str(specs),type(got) is dict)
    for row in got.values():row["amount"]=Decimal("999")
    got.clear()
    check("source unchanged by output modifications "+str(specs),[fingerprint(r) for r in source]==before)
for invalid in (None,{},(),"rows",iter([])):
    expect("wrong outer "+type(invalid).__name__,TypeError,lambda v=invalid:index(v))
for invalid in (None,[],(),"P001",UserDict(sample())):
    expect("wrong row "+type(invalid).__name__,TypeError,lambda v=invalid:index([sample(),v]))
for key in sample():
    invalid=sample();del invalid[key]
    expect("missing "+key,ValueError,lambda v=invalid:index([v]))
expect("extra exact string field",ValueError,lambda:index([{**sample(),"ammount":Decimal("1")}]))
class TextSubclass(str):pass
class DecimalSubclass(Decimal):pass
for field,values in (
    ("payment_id",[1,True,None,TextSubclass("P001")]),
    ("amount",["100",1,1.0,True,None,DecimalSubclass("10")]),
    ("currency",[None,1,TextSubclass("USD")]),
):
    for value in values:
        expect(field+" wrong "+type(value).__name__,TypeError,lambda k=field,v=value:index([copy_change(k,v)]))
for field,values in (
    ("payment_id",[""," \t\n"]),
    ("currency",["usd","JPY"," USD"]),
    ("amount",[Decimal(v) for v in ("NaN","sNaN","Infinity","-Infinity")]),
):
    for i,value in enumerate(values):
        invalid=copy_change(field,value);invalid["payment_id"]="P002" if field!="payment_id" else value
        first=sample();before=(fingerprint(first),fingerprint(invalid))
        expect(field+" domain "+str(i),ValueError,lambda r=invalid:index([first,r]))
        check("source unchanged after invalid domain "+field+str(i),(fingerprint(first),fingerprint(invalid))==before)
# Duplicate identical, differing payload and nonadjacent cases.
for seq in ([sample(),sample()], [sample(),record("P001","-25","EUR")],
            [sample(),record("P002"),sample()]):
    before=[fingerprint(r) for r in seq]
    expect("duplicate ID sequence length "+str(len(seq)),ValueError,lambda s=seq:index(s))
    check("duplicate rejection preserves rows",[fingerprint(r) for r in seq]==before)

# Container and field-key overrides.
class PlainList(list):pass
class PlainDict(dict):pass
class HidingList(list):
    calls=0
    def __iter__(self):
        self.calls+=1
        return iter([sample()])
class MutatingList(list):
    calls=0
    def __iter__(self):
        self.calls+=1
        self.append(record("P999"))
        return super().__iter__()
class ChangingDict(dict):
    calls=0
    def __getitem__(self,key):
        self.calls+=1
        if key=="amount":return Decimal("999")
        return super().__getitem__(key)
expect("plain list subclass",TypeError,lambda:index(PlainList([sample()])))
expect("plain dict subclass",TypeError,lambda:index([PlainDict(sample())]))
hidden=HidingList([sample(),"invalid"])
expect("list hides invalid later row",TypeError,lambda:index(hidden))
check("hidden iterator not invoked",hidden.calls==0)
mutating=MutatingList([sample()])
expect("mutating list subclass",TypeError,lambda:index(mutating))
check("mutating iterator not invoked or source changed",mutating.calls==0 and len(mutating)==1)
row=ChangingDict(sample());before=fingerprint(row)
expect("dict overriding lookup",TypeError,lambda:index([row]))
check("custom lookup not invoked",row.calls==0 and fingerprint(row)==before)
expect("non-string key representation",TypeError,lambda:index([{**sample(),1:"invalid"}]))
keyrow={TextSubclass(k) if k=="amount" else k:v for k,v in sample().items()}
expect("string subclass field key",TypeError,lambda:index([keyrow]))
class Mimic:
    calls=0
    def __hash__(self):return hash("amount")
    def __eq__(self,other):
        self.calls+=1
        return other=="amount"
fake=Mimic()
keyrow={fake if k=="amount" else k:v for k,v in sample().items()}
expect("equal non-string impersonating field key",TypeError,lambda:index([keyrow]))
check("non-string equality never called by validator",fake.calls==0)

# Decimal classification only: preserve precision, flags, traps, identity.
def state(c):
    return(c.prec,c.rounding,c.Emin,c.Emax,c.capitals,c.clamp,dict(c.flags),dict(c.traps))
policy=Context(prec=2,rounding=ROUND_DOWN,Emin=-2,Emax=2,clamp=1)
for sig in policy.traps:policy.traps[sig]=True
for sig in policy.flags:policy.flags[sig]=True
with localcontext(policy) as c:
    snap=state(c)
    native(loader.loadTestsFromTestCase(lab.TestPaymentIndex),"native six methods hostile context")
    for literal in ("0","-0.000","1e10000","1e-10000","-1000.125"):
        row=record(amount=literal);got=index([row])
        check("exact unchanged amount "+literal,got["P001"]["amount"] is row["amount"])
        check("hostile success state "+literal,getcontext() is c and state(c)==snap)
    for literal in ("NaN","sNaN","Infinity","-Infinity"):
        expect("hostile rejects "+literal,ValueError,lambda l=literal:index([sample(),record("P002",l)]))
        check("hostile error state "+literal,getcontext() is c and state(c)==snap)
# Supplemental prompts: source identity, membership and dictionary semantics.
d=sample()
check("E1 key vs value membership","currency" in d and "USD" not in d and "USD" in d.values())
missing={"currency":"USD"}
expect("E2 required lookup",KeyError,lambda:missing["amount"])
sentinel=object()
check("E2 absence distinct from None and zero",missing.get("amount",sentinel) is sentinel and {"amount":None}.get("amount",sentinel) is None and {"amount":Decimal("0")}.get("amount",sentinel)==Decimal("0"))
revised=d.copy();revised["currency"]="EUR"
check("E3 metadata change not conversion",revised["amount"] is d["amount"] and revised["currency"]!=d["currency"])
ordinary={"P001":record("P001","100")};ordinary["P001"]=record("P001","200")
check("E4 naive assignment loses prior observation",len(ordinary)==1 and ordinary["P001"]["amount"]==Decimal("200"))
expect("E4 index rejects instead",ValueError,lambda:index([record("P001","100"),record("P001","200")]))
check("E5 case-distinct IDs accepted",list(index([record("P001"),record("p001")]))==["P001","p001"])
check("E5 whitespace not normalized",list(index([record("P001"),record(" P001 ")]))==["P001"," P001 "])
check("E6 compound source key distinguishes IDs",len({("SYS-A","P001"):1,("SYS-B","P001"):2})==2)
notes={"payment_id":"P001","notes":["new"]};copy=notes.copy();copy["notes"].append("reviewed")
check("E7 nested notes shared",notes["notes"]==["new","reviewed"] and copy["notes"] is notes["notes"])
d={"A":1,"B":2,"C":3};view=d.keys();snap=list(d.items());d["B"]=4
check("E8 update does not move key",list(d)==["A","B","C"])
del d["B"];d["B"]=5
check("E8 deletion and reinsertion moves key",list(d)==["A","C","B"] and list(view)==["A","C","B"])
check("outer snapshot remains prior order and scalar values",snap==[("A",1),("B",2),("C",3)])
check("numeric-bool equal keys collide",len({1:"int",True:"bool",1.0:"float"})==1)
check("equal entries compare equal regardless of insertion order",{"A":1,"B":2}=={"B":2,"A":1})
raw=[("amount",Decimal("100")),("amount",Decimal("200"))]
check("source duplicate field lost at construction",len(dict(raw))==1 and dict(raw)["amount"]==Decimal("200"))
print(f"TOTAL {passed}/{passed+failed}, failures={failed}")
sys.exit(bool(failed))
