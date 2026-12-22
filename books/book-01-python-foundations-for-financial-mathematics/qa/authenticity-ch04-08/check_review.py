"""Exact listings, independent selection oracle, and separate exercise checks."""
from pathlib import Path
from decimal import Decimal, localcontext, getcontext
from contextlib import redirect_stdout, redirect_stderr
from itertools import product, permutations
from collections import UserDict
import hashlib
import io
import re
import sys
import types
import unittest

source=Path(sys.argv[1]).read_text()
blocks=re.findall(r"(?ms)^\x60\x60\x60python[^\n]*\n(.*?)^\x60\x60\x60[ \t]*$",source)
assert len(blocks)==4
print(sys.version,sys.platform)
passed=failed=0
def check(label,predicate,quiet=False):
    global passed,failed
    try:
        assert predicate(),label
    except Exception as exc:
        failed+=1
        print("FAIL",label,repr(exc))
    else:
        passed+=1
        if not quiet: print("PASS",label)
def reject(kind,fn):
    try:fn()
    except kind:return True
    except Exception as exc:
        print("unexpected",type(exc).__name__)
        return False
    print("unexpected acceptance")
    return False
scope={}
for i,code in enumerate(blocks,1):
    compile(code,f"listing {i}","exec")
    print("COMPILE",i,hashlib.sha256(code.encode()).hexdigest())
for i,code in enumerate(blocks[:-1],1):
    exec(code,scope)
    print("EXEC",i)
lab=types.ModuleType("sorting_filtering_lab")
sys.modules[lab.__name__]=lab
capture=io.StringIO()
with redirect_stdout(capture),redirect_stderr(capture):
    exec(blocks[-1],lab.__dict__)
assert not capture.getvalue()
print("LAB import silent")
rank=lab.ranked_positions
loader=unittest.TestLoader()
assert loader.loadTestsFromTestCase(lab.ReportTests).countTestCases()==7
def native(suite):
    result=unittest.TextTestRunner(stream=sys.stdout,verbosity=2).run(suite)
    return result.wasSuccessful() and not result.skipped
check("native seven together",lambda:native(loader.loadTestsFromTestCase(lab.ReportTests)))
for method in loader.getTestCaseNames(lab.ReportTests):
    check("native alone "+method,lambda:native(lab.ReportTests(method)))
def row(pid="A",ccy="USD",amount="0"):
    return {"position_id":pid,"currency":ccy,"market_value":Decimal(amount)}
def report(entries,ccy="USD",minimum=Decimal("0"),limit=10):
    return rank(entries,currency=ccy,minimum=minimum,limit=limit)
def fingerprint(v):
    if type(v) is dict:return (id(v),tuple((id(k),fingerprint(x)) for k,x in v.items()))
    if type(v) is list:return (id(v),tuple(fingerprint(x) for x in v))
    return (id(v),type(v),repr(v))
def oracle(entries,ccy,threshold,limit,ascending=False):
    # Independently pick best remaining record by explicit pairwise comparison.
    remaining=[r for r in entries if r["currency"]==ccy and r["market_value"]>=threshold]
    result=[]
    while remaining and len(result)<limit:
        best=0
        for j in range(1,len(remaining)):
            a,b=remaining[j],remaining[best]
            av,bv=a["market_value"],b["market_value"]
            if (av<bv if ascending else av>bv) or (av==bv and a["position_id"]<b["position_id"]):
                best=j
        result.append(remaining.pop(best))
    return result
def valid(specs,ccy,minimum,limit,fn=rank,ascending=False):
    src=[row(*s) for s in specs]
    before=fingerprint(src)
    threshold=Decimal(minimum)
    expected=oracle(src,ccy,threshold,limit,ascending)
    got=fn(src,currency=ccy,minimum=threshold,limit=limit)
    if type(got) is not list or got!=expected or got is src:return False
    if len({id(r) for r in got})!=len(got):return False
    for actual,original in zip(got,expected):
        if type(actual) is not dict or actual is original or any(actual[k] is not original[k] for k in original):return False
    repeat=fn(src,currency=ccy,minimum=threshold,limit=limit)
    if got is repeat or any(a is b for a,b in zip(got,repeat)):return False
    for r in got:r.clear()
    got.clear()
    return fingerprint(src)==before and repeat==expected
# Ordered ID permutations, two currencies, four amount representations; varied thresholds/limits.
ids=("A","a","B")
values=("0","-0.00","1.00","2")
grid=0
for n in range(4):
    for ordered in permutations(ids,n):
        for states in product(tuple(product(("USD","EUR"),values)),repeat=n):
            specs=[(k,c,q) for k,(c,q) in zip(ordered,states)]
            for ccy in ("USD","EUR"):
                for threshold,limit in (("0",0),("0",10),("1",1),("1.01",2)):
                    check("grid "+repr((specs,ccy,threshold,limit)),lambda:valid(specs,ccy,threshold,limit),quiet=True)
                    grid+=1
print("GRID",grid)
special=[("Z","USD","1e10000"),("A","USD","1.000"),("a","USD","1"),("B","USD","1e-10000"),("Z0","USD","-0.00"),("A0","USD","0"),("EU","EUR","9e10000")]
for t in ("0","-0.000","1e-10000","1","1.0001","1e10000"):
    for limit in (0,1,6,10**100):
        check("extreme threshold/limit "+str((t,limit)),lambda:valid(special,"USD",t,limit))
for bad in (None,{},(),"positions",iter([])):
    check("outer "+type(bad).__name__,lambda:reject(TypeError,lambda:report(bad)))
for bad in (None,[],(),"row",UserDict(row())):
    check("later row "+type(bad).__name__,lambda:reject(TypeError,lambda:report([row("B","USD","1"),bad],limit=0)))
for key in row():
    bad=row("B");del bad[key]
    check("missing "+key,lambda:reject(ValueError,lambda:report([row(),bad],limit=0)))
check("extra key",lambda:reject(ValueError,lambda:report([{**row(),"extra":1}],limit=0)))
class Text(str):pass
class Quantity(Decimal):pass
class Count(int):pass
for value in (None,1,True,Text("USD")):
    check("currency arg type "+type(value).__name__,lambda:reject(TypeError,lambda:report([],ccy=value)))
for value in ("usd","GBP"," USD",""):
    check("currency arg domain "+repr(value),lambda:reject(ValueError,lambda:report([],ccy=value)))
for value in (None,1,True,1.0,"1",Quantity("1")):
    check("minimum arg type "+type(value).__name__,lambda:reject(TypeError,lambda:report([],minimum=value)))
for value in ("-1","NaN","sNaN","Infinity","-Infinity"):
    check("minimum domain "+value,lambda:reject(ValueError,lambda:report([],minimum=Decimal(value))))
for value in (True,None,1.0,"1",Count(1)):
    check("limit type "+type(value).__name__,lambda:reject(TypeError,lambda:report([],limit=value)))
check("negative limit",lambda:reject(ValueError,lambda:report([],limit=-1)))
for field,values in (("position_id",(None,1,True,Text("A"))),("currency",(None,1,Text("EUR"))),("market_value",(None,1,True,1.0,"1",Quantity("1")))):
    for value in values:
        check("row scalar "+field+" "+type(value).__name__,lambda:reject(TypeError,lambda:report([row("A"),{**row("B","EUR"),field:value}],limit=0)))
for pid in (""," A","A "," ","\u00a0"):
    check("invalid ID "+repr(pid),lambda:reject(ValueError,lambda:report([row(pid,"EUR")],limit=0)))
check("valid internal whitespace",lambda:valid([("A B","USD","1"),("AB","USD","1")],"USD","0",10))
for q in ("NaN","sNaN","Infinity","-Infinity","-0.01","-1e-10000"):
    bad=[row("A","USD","100"),row("B","EUR",q)];before=fingerprint(bad)
    check("invalid excluded value "+q,lambda:reject(ValueError,lambda:report(bad,minimum=Decimal("999"),limit=0)) and fingerprint(bad)==before)
for entries in ([row("A"),row("A","EUR")],[row("A"),row("A")],[row("A"),row("B"),row("A","EUR","9")]):
    check("duplicate across full snapshot "+repr(entries),lambda:reject(ValueError,lambda:report(entries,limit=0)))
check("unsupported currency excluded",lambda:reject(ValueError,lambda:report([row("A","GBP")],limit=0)))
class ReplacingDict(dict):
    def __getitem__(self,k):return Decimal("999") if k=="market_value" else super().__getitem__(k)
class PlainDict(dict):pass
class PlainList(list):pass
class HiddenList(list):
    def __iter__(self):return iter([row("B","USD","1")])
class MutatingList(list):
    def __iter__(self):
        self.append(row("INJECTED","USD","1"))
        return super().__iter__()
for label,bad in (("plain list",PlainList([row()])),("hidden list",HiddenList([None])),("plain row",[PlainDict(row())]),("substituting row",[ReplacingDict(row())])):
    check("exact "+label,lambda:reject(TypeError,lambda:report(bad)))
mut=MutatingList([row()])
before=list.copy(mut)
check("mutating list rejected and unchanged",lambda:reject(TypeError,lambda:report(mut)) and list.copy(mut)==before)
class EquivalentKey:
    def __init__(self,key):self.key=key
    def __hash__(self):return hash(self.key)
    def __eq__(self,other):return self.key==other
for key in (Text("market_value"),EquivalentKey("market_value"),1):
    bad=row("B","EUR");value=bad.pop("market_value");bad[key]=value
    check("exact key "+type(key).__name__,lambda:reject(TypeError,lambda:report([row(),bad],limit=0)))
def ctx(c):
    return (c.prec,c.rounding,c.Emin,c.Emax,c.capitals,c.clamp,dict(c.traps),dict(c.flags))
with localcontext() as c:
    c.prec=2;c.Emin=-2;c.Emax=2
    for sig in c.traps:c.traps[sig]=True
    for sig in c.flags:c.flags[sig]=True
    before=ctx(c)
    check("native constrained context",lambda:native(loader.loadTestsFromTestCase(lab.ReportTests)))
    check("native leaves context unchanged",lambda:ctx(getcontext())==before)
    for t in ("0","1.00001","1e-10000","1e10000"):
        check("constrained extreme "+t,lambda:valid(special,"USD",t,10) and ctx(getcontext())==before)
    for q in ("NaN","sNaN","Infinity","-1e-10000"):
        check("constrained excluded invalid "+q,lambda:reject(ValueError,lambda:report([row("A","EUR",q)],limit=0)) and ctx(getcontext())==before)
# Exercise 1: alternative ascending variant, separate from primary contract.
variant=blocks[-1].split("def sample_positions()",1)[0]
assert variant.count("key=position_value_key, reverse=True")==1
variant=variant.replace("key=position_value_key, reverse=True","key=position_value_key")
ns={}
exec(variant,ns)
sample=[("ZETA","USD","100"),("EU-1","EUR","900"),("BETA","USD","250"),("ALPHA","USD","100"),("ZERO","USD","0")]
check("P1 ascending variant",lambda:valid(sample,"USD","0",10,ns["ranked_positions"],ascending=True))
check("P1 expected order",lambda:[r["position_id"] for r in ns["ranked_positions"](lab.sample_positions(),currency="USD",minimum=Decimal("0"),limit=10)]==["ZERO","ALPHA","ZETA","BETA"])
check("P2 tuple reverse changes both",lambda:[r[0] for r in scope["wrong_ties"]]==["BETA","ZETA","ALPHA"])
check("P3 explicit 0.01 threshold step",lambda:[r["position_id"] for r in report([row("AT","USD","100"),row("BELOW","USD","99.99")],minimum=Decimal("100"))]==["AT"])
original=report(lab.sample_positions())
for specs in permutations(sample):
    check("P4 permutation",lambda:report([row(*s) for s in specs])==original,quiet=True)
print("P4 PERMUTATIONS",120)
# P5 design: account/instrument pair, or lot/source key as needed.
check("P5 composite identity",lambda:len({("acct1","bond"),("acct2","bond")})==2)
# P6 design-only rejection report, not a silent-zero policy; example rejects missing.
check("P6 missing value not zero",lambda:reject(ValueError,lambda:report([{"position_id":"M","currency":"USD"}])))
# P7 exercise-only wrapper: known caller-supplied snapshot ID; primary function unchanged.
def with_metadata(entries,snapshot_id,ccy,minimum,limit):
    if type(snapshot_id) is not str or not snapshot_id.strip():raise ValueError("snapshot ID")
    return {"snapshot_id":snapshot_id,"currency":ccy,"minimum":minimum,"limit":limit,"rows":rank(entries,currency=ccy,minimum=minimum,limit=limit)}
src=lab.sample_positions();before=fingerprint(src)
check("P7 metadata wrapper",lambda:with_metadata(src,"S1","USD",Decimal("100"),2)=={"snapshot_id":"S1","currency":"USD","minimum":Decimal("100"),"limit":2,"rows":report(src,minimum=Decimal("100"),limit=2)} and fingerprint(src)==before)
# P8 design-only: quantities have unrelated units, prices/multipliers/as-of/FX may differ.
check("P9 unsupported excluded currency",lambda:reject(ValueError,lambda:report([row("A","GBP","1")],minimum=Decimal("999"),limit=0)))
print("TOTAL",passed+failed,"PASS",passed,"FAIL",failed)
sys.exit(bool(failed))
