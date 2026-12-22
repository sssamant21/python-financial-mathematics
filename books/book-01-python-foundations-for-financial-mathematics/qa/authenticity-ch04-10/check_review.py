"""Exact listings, independent join oracle, schema and exercise checks."""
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
        if not quiet:print("PASS",label)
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
lab=types.ModuleType("securities_portfolios_lab")
sys.modules[lab.__name__]=lab
capture=io.StringIO()
with redirect_stdout(capture),redirect_stderr(capture):
    exec(blocks[-1],lab.__dict__)
assert not capture.getvalue()
print("LAB import silent")
enrich=lab.enrich_portfolio
loader=unittest.TestLoader()
assert loader.loadTestsFromTestCase(lab.PortfolioTests).countTestCases()==7
def native(suite):
    result=unittest.TextTestRunner(stream=sys.stdout,verbosity=2).run(suite)
    return result.wasSuccessful() and not result.skipped
check("native seven together",lambda:native(loader.loadTestsFromTestCase(lab.PortfolioTests)))
for method in loader.getTestCaseNames(lab.PortfolioTests):
    check("native alone "+method,lambda:native(lab.PortfolioTests(method)))
def security(sid="A",name="Shared Name",ccy="USD"):
    return {"security_id":sid,"name":name,"quote_currency":ccy}
def holding(sid="A",q="0"):
    return {"security_id":sid,"quantity":Decimal(q)}
def portfolio(entries,pid="P",snap="S"):
    return {"portfolio_id":pid,"snapshot_id":snap,"holdings":entries}
def change(v,k,x):
    v[k]=x;return v
def drop(v,k):
    del v[k];return v
def fingerprint(v):
    if type(v) is dict:return (id(v),tuple((id(k),fingerprint(x)) for k,x in v.items()))
    if type(v) is list:return (id(v),tuple(fingerprint(x) for x in v))
    return (id(v),type(v),repr(v))
def oracle(cat,p):
    rows=[]
    for h in p["holdings"]:
        matches=[s for s in cat if s["security_id"]==h["security_id"]]
        assert len(matches)==1
        s=matches[0]
        rows.append({"portfolio_id":p["portfolio_id"],"snapshot_id":p["snapshot_id"],"security_id":h["security_id"],"name":s["name"],"quote_currency":s["quote_currency"],"quantity":h["quantity"]})
    return {"portfolio_id":p["portfolio_id"],"snapshot_id":p["snapshot_id"],"holdings":rows}
def valid(cat,p):
    before=fingerprint(cat),fingerprint(p)
    expected=oracle(cat,p)
    got=enrich(cat,p)
    if got!=expected or type(got) is not dict or type(got["holdings"]) is not list:return False
    mut=[got,got["holdings"],*got["holdings"]]
    src_mut={id(cat),id(p),id(p["holdings"]),*(id(r) for r in cat),*(id(r) for r in p["holdings"])}
    if len({id(x) for x in mut})!=len(mut) or {id(x) for x in mut}&src_mut:return False
    if any(got[k] is not p[k] for k in ("portfolio_id","snapshot_id")):return False
    for actual,original in zip(got["holdings"],expected["holdings"]):
        if type(actual) is not dict or any(actual[k] is not original[k] for k in original):return False
    again=enrich(cat,p)
    if {id(x) for x in mut}&{id(again),id(again["holdings"]),*(id(x) for x in again["holdings"])}:return False
    for r in got["holdings"]:r.clear()
    got["holdings"].clear();got.clear()
    return again==expected and (fingerprint(cat),fingerprint(p))==before
# Catalog permutations/subsets, holding permutations/subsets, 5 quantities each;
# same display names do not imply same security, case is preserved.
ids=("A","a","B")
amounts=("0","-0.000","0.25","1e10000","1e-10000")
metadata={"A":("Shared Name","USD"),"a":("Shared Name","EUR"),"B":("Other Name","USD")}
grid=0
for n in range(4):
    for keys in permutations(ids,n):
        cat=[security(k,*metadata[k]) for k in keys]
        for m in range(n+1):
            for hkeys in permutations(keys,m):
                for qs in product(amounts,repeat=m):
                    p=portfolio([holding(k,q) for k,q in zip(hkeys,qs)])
                    check("grid "+repr((cat,p)),lambda:valid(cat,p),quiet=True)
                    grid+=1
print("GRID",grid)
cat=[security("A B","Same Name","USD"),security("AB","Same Name","EUR")]
check("internal whitespace and duplicate names",lambda:valid(cat,portfolio([holding("AB","0"),holding("A B","1")],"P 1","S 1")))
for bad in (None,{},(),"catalog",iter([])):
    check("catalog type "+type(bad).__name__,lambda:reject(TypeError,lambda:enrich(bad,portfolio([]))))
for bad in (None,[],(),"row",UserDict(security())):
    check("unused catalog row "+type(bad).__name__,lambda:reject(TypeError,lambda:enrich([security("B"),bad],portfolio([]))))
for bad in (None,[],(),"portfolio",UserDict(portfolio([]))):
    check("portfolio type "+type(bad).__name__,lambda:reject(TypeError,lambda:enrich([],bad)))
for bad in (None,{},(),"holdings",iter([])):
    check("holdings type "+type(bad).__name__,lambda:reject(TypeError,lambda:enrich([],portfolio(bad))))
for bad in (None,[],(),"holding",UserDict(holding())):
    check("later holding "+type(bad).__name__,lambda:reject(TypeError,lambda:enrich([security()],portfolio([holding(),bad]))))
for field in security():
    check("catalog missing "+field,lambda:reject(ValueError,lambda:enrich([drop(security(),field)],portfolio([]))))
check("catalog extra",lambda:reject(ValueError,lambda:enrich([{**security(),"extra":1}],portfolio([]))))
for field in portfolio([]):
    check("portfolio missing "+field,lambda:reject(ValueError,lambda:enrich([],drop(portfolio([]),field))))
check("portfolio extra",lambda:reject(ValueError,lambda:enrich([],{**portfolio([]),"extra":1})))
for field in holding():
    check("holding missing "+field,lambda:reject(ValueError,lambda:enrich([security()],portfolio([drop(holding(),field)]))))
check("holding extra",lambda:reject(ValueError,lambda:enrich([security()],portfolio([{**holding(),"extra":1}]))))
class Text(str):pass
class Quantity(Decimal):pass
for field in security():
    for bad in (None,1,True,Text("A")):
        check("catalog scalar "+field+" "+type(bad).__name__,lambda:reject(TypeError,lambda:enrich([change(security(),field,bad)],portfolio([]))))
    for bad in (""," A","A ","\u00a0"):
        check("catalog text "+field+repr(bad),lambda:reject(ValueError,lambda:enrich([change(security(),field,bad)],portfolio([]))))
for bad in ("usd","GBP"):
    check("unsupported unused currency "+bad,lambda:reject(ValueError,lambda:enrich([security(ccy=bad)],portfolio([]))))
for field in ("portfolio_id","snapshot_id"):
    for bad in (None,1,Text("P")):
        check("parent scalar "+field+" "+type(bad).__name__,lambda:reject(TypeError,lambda:enrich([],change(portfolio([]),field,bad))))
    for bad in (""," P","P ","\u00a0"):
        check("parent text "+field+repr(bad),lambda:reject(ValueError,lambda:enrich([],change(portfolio([]),field,bad))))
for bad in (None,1,True,Text("A")):
    check("holding ID type "+type(bad).__name__,lambda:reject(TypeError,lambda:enrich([security()],portfolio([change(holding(),"security_id",bad)]))))
for bad in (""," A","A ","\u00a0"):
    check("holding ID domain "+repr(bad),lambda:reject(ValueError,lambda:enrich([security()],portfolio([holding(bad)]))))
for bad in (None,1,True,1.0,"1",Quantity("1")):
    check("quantity type "+type(bad).__name__,lambda:reject(TypeError,lambda:enrich([security()],portfolio([change(holding(),"quantity",bad)]))))
for q in ("NaN","sNaN","Infinity","-Infinity","-1","-1e-10000"):
    c=[security("A"),security("B")];p=portfolio([holding("A","1"),holding("B",q)]);before=fingerprint(c),fingerprint(p)
    check("later quantity "+q,lambda:reject(ValueError,lambda:enrich(c,p)) and (fingerprint(c),fingerprint(p))==before)
for c in ([security(),security()],[security(),security(name="Renamed",ccy="EUR")],[security(),security("B"),security()]):
    check("duplicate catalog "+repr(c),lambda:reject(ValueError,lambda:enrich(c,portfolio([]))))
for h in ([holding(),holding()],[holding("A","1"),holding("A","0")],[holding(),holding("B"),holding()]):
    check("duplicate holding "+repr(h),lambda:reject(ValueError,lambda:enrich([security(),security("B")],portfolio(h))))
for q in ("0","-0.000","1"):
    c=[security()];p=portfolio([holding("A","1"),holding("UNKNOWN",q)]);before=fingerprint(c),fingerprint(p)
    check("unknown later reference "+q,lambda:reject(ValueError,lambda:enrich(c,p)) and (fingerprint(c),fingerprint(p))==before)
check("case-distinct unknown reference",lambda:reject(ValueError,lambda:enrich([security("A")],portfolio([holding("a")]))))
check("empty catalog nonempty holdings",lambda:reject(ValueError,lambda:enrich([],portfolio([holding()]))))
# Representation probes on all five containers; field-key probes on all three schemas.
class ReplacingDict(dict):
    def __getitem__(self,k):
        return {"name":"Injected Name","portfolio_id":"INJECTED","quantity":Decimal("999")}[k] if k in {"name","portfolio_id","quantity"} else super().__getitem__(k)
class PlainList(list):pass
class PlainDict(dict):pass
class HiddenCatalog(list):
    def __iter__(self):return iter([security()])
class HiddenHoldings(list):
    def __iter__(self):return iter([holding()])
class MutatingCatalog(list):
    def __iter__(self):
        self.append(security("INJECTED"));return super().__iter__()
class MutatingHoldings(list):
    def __iter__(self):
        self.append(holding("B"));return super().__iter__()
for label,c,p in (
    ("plain catalog",PlainList([security()]),portfolio([])),
    ("hidden catalog",HiddenCatalog([None]),portfolio([holding()])),
    ("plain catalog row",[PlainDict(security())],portfolio([holding()])),
    ("substituting catalog row",[ReplacingDict(security())],portfolio([holding()])),
    ("plain parent",[security()],PlainDict(portfolio([]))),
    ("substituting parent",[security()],ReplacingDict(portfolio([]))),
    ("plain holdings",[security()],portfolio(PlainList([holding()]))),
    ("hidden holdings",[security()],portfolio(HiddenHoldings([None]))),
    ("plain holding",[security()],portfolio([PlainDict(holding())])),
    ("substituting holding",[security()],portfolio([ReplacingDict(holding())])),
):
    check("exact "+label,lambda:reject(TypeError,lambda:enrich(c,p)))
c=MutatingCatalog([security()]);before=list.copy(c)
check("mutating catalog rejected before mutation",lambda:reject(TypeError,lambda:enrich(c,portfolio([]))) and list.copy(c)==before)
h=MutatingHoldings([holding()]);before=list.copy(h)
check("mutating holdings rejected before mutation",lambda:reject(TypeError,lambda:enrich([security(),security("B")],portfolio(h))) and list.copy(h)==before)
class EquivalentKey:
    def __init__(self,key):self.key=key
    def __hash__(self):return hash(self.key)
    def __eq__(self,other):return self.key==other
for key in (Text("name"),EquivalentKey("name"),1):
    r=security();value=r.pop("name");r[key]=value
    check("exact catalog key "+type(key).__name__,lambda:reject(TypeError,lambda:enrich([r],portfolio([]))))
for key in (Text("snapshot_id"),EquivalentKey("snapshot_id"),1):
    p=portfolio([]);value=p.pop("snapshot_id");p[key]=value
    check("exact parent key "+type(key).__name__,lambda:reject(TypeError,lambda:enrich([],p)))
for key in (Text("quantity"),EquivalentKey("quantity"),1):
    r=holding();value=r.pop("quantity");r[key]=value
    check("exact holding key "+type(key).__name__,lambda:reject(TypeError,lambda:enrich([security()],portfolio([r]))))
def ctx(c):
    return (c.prec,c.rounding,c.Emin,c.Emax,c.capitals,c.clamp,dict(c.traps),dict(c.flags))
with localcontext() as c:
    c.prec=2;c.Emin=-2;c.Emax=2
    for sig in c.traps:c.traps[sig]=True
    for sig in c.flags:c.flags[sig]=True
    before=ctx(c)
    check("native constrained context",lambda:native(loader.loadTestsFromTestCase(lab.PortfolioTests)))
    check("native context unchanged",lambda:ctx(getcontext())==before)
    check("extreme signed zero context",lambda:valid([security("A"),security("B"),security("C")],portfolio([holding("A","1e10000"),holding("B","1e-10000"),holding("C","-0.000")])) and ctx(getcontext())==before)
    for q in ("NaN","sNaN","Infinity","-1e-10000"):
        check("constrained invalid "+q,lambda:reject(ValueError,lambda:enrich([security()],portfolio([holding(q=q)]))) and ctx(getcontext())==before)
# Local exercise evidence, variants separated from primary API.
c=lab.sample_catalog();p=lab.sample_portfolio();expected=enrich(c,p)
check("P1 reverse catalog",lambda:enrich(list(reversed(c)),p)==expected)
check("P2 unused valid security",lambda:enrich([*c,security("UNUSED")],p)==expected)
check("P3 extra field",lambda:reject(ValueError,lambda:enrich([security()],portfolio([{**holding(),"extra":1}]))))
check("P3 numeric ID",lambda:reject(TypeError,lambda:enrich([security()],portfolio([change(holding(),"security_id",1)]))))
def combine():
    cat=[security()]
    reports=[enrich(cat,portfolio([holding("A","1")],"P1","S")),enrich(cat,portfolio([holding("A","2")],"P2","S"))]
    keys=[(r["portfolio_id"],r["snapshot_id"],r["security_id"]) for report in reports for r in report["holdings"]]
    return keys==[("P1","S","A"),("P2","S","A")] and len(set(keys))==2
check("P4 combined portfolio identity",combine)
check("P5 different lots composite identity",lambda:len({("P","S","A","L1"),("P","S","A","L2")})==2)
# P6 separate tagged-catalog exercise: plain dict + exact list of immutable text tags.
def tag_report(cat,p):
    if type(cat) is not list:raise TypeError("catalog list")
    projected=[];tag_rows=[]
    for entry in cat:
        if type(entry) is not dict or any(type(k) is not str for k in entry):raise TypeError("catalog row")
        if set(entry)!={"security_id","name","quote_currency","tags"}:raise ValueError("tag schema")
        values=entry["tags"]
        if type(values) is not list or any(type(t) is not str for t in values):raise TypeError("tags")
        projected.append({key:entry[key] for key in ("security_id","name","quote_currency")})
        tag_rows.append((entry["security_id"],values))
    report=enrich(projected,p)
    tags=dict(tag_rows)
    for r in report["holdings"]:r["tags"]=tags[r["security_id"]].copy()
    return report
def tag_probe():
    c=[{**security(),"tags":["synthetic"]}]
    assert c[0].copy()["tags"] is c[0]["tags"]
    p=portfolio([holding()])
    first=tag_report(c,p);second=tag_report(c,p)
    first["holdings"][0]["tags"].append("changed")
    return c[0]["tags"]==["synthetic"] and second["holdings"][0]["tags"]==["synthetic"]
check("P6 tags independently copied",tag_probe)
check("P6 invalid tag type",lambda:reject(TypeError,lambda:tag_report([{**security(),"tags":[{}]}],portfolio([holding()]))))
# P7 price provenance design only.
check("P8 label change not conversion",lambda:enrich([security(ccy="EUR")],portfolio([holding(q="2")]))["holdings"][0]["quantity"]==enrich([security(ccy="USD")],portfolio([holding(q="2")]))["holdings"][0]["quantity"]==Decimal("2"))
# P9 rejection design; actual strict join rejects unknown, including zero.
check("P9 no substitution for missing",lambda:reject(ValueError,lambda:enrich([security()],portfolio([holding("UNKNOWN","0")]))))
print("TOTAL",passed+failed,"PASS",passed,"FAIL",failed)
sys.exit(bool(failed))
