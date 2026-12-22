"""Execute exact listings and independently check nested schema and ownership."""
from pathlib import Path
from decimal import Decimal, localcontext, getcontext
from contextlib import redirect_stdout, redirect_stderr
from copy import copy, deepcopy
from collections import UserDict
import hashlib
import io
import re
import sys
import types
import unittest

source = Path(sys.argv[1]).read_text()
blocks = re.findall(r"(?ms)^\x60\x60\x60python[^\n]*\n(.*?)^\x60\x60\x60[ \t]*$",source)
assert len(blocks)==4
print(sys.version, sys.platform)
passed=failed=0
def check(label, predicate):
    global passed,failed
    try:
        assert predicate(), label
    except Exception as err:
        failed+=1
        print("FAIL",label,repr(err))
    else:
        passed+=1
        print("PASS",label)
def expect(kind, value):
    try:
        flatten(value)
    except kind:
        return True
    except Exception as exc:
        print("unexpected exception",type(exc).__name__)
        return False
    print("unexpected acceptance")
    return False
for i,code in enumerate(blocks,1):
    compile(code,f"listing {i}","exec")
    print("COMPILE",i,hashlib.sha256(code.encode()).hexdigest())
scope={}
for i,code in enumerate(blocks[:3],1):
    exec(code,scope)
    print("EXEC",i)
lab=types.ModuleType("nested_structures_lab")
sys.modules[lab.__name__]=lab
out=io.StringIO()
with redirect_stdout(out),redirect_stderr(out):
    exec(blocks[-1],lab.__dict__)
assert not out.getvalue()
print("LAB import silent")
flatten=lab.flatten_portfolio
loader=unittest.TestLoader()
def native(suite):
    result=unittest.TextTestRunner(stream=sys.stdout,verbosity=2).run(suite)
    return result.wasSuccessful() and not result.skipped
assert loader.loadTestsFromTestCase(lab.TestNestedPortfolio).countTestCases()==6
check("native six together",lambda:native(loader.loadTestsFromTestCase(lab.TestNestedPortfolio)))
for method in loader.getTestCaseNames(lab.TestNestedPortfolio):
    check("native alone "+method,lambda:native(lab.TestNestedPortfolio(method)))

def pos(id="FUND-A", q="0"):
    return {"instrument_id":id,"quantity":Decimal(q)}
def portfolio(positions=None,id="PORT-01",currency="USD"):
    return {"portfolio_id":id,"currency":currency,"positions":[pos()] if positions is None else positions}
def fingerprint(value):
    # Plain supported dictionaries/lists only; preserve scalar identity and Decimal representation.
    if type(value) is dict:
        return (id(value),tuple((id(k),fingerprint(v)) for k,v in value.items()))
    if type(value) is list:
        return (id(value),tuple(fingerprint(v) for v in value))
    return (id(value),type(value),repr(value))
def change(value, key, replacement):
    value[key]=replacement
    return value
def drop(value, key):
    del value[key]
    return value
def valid(portfolio_id,currency,specs):
    source=portfolio([pos(*s) for s in specs],portfolio_id,currency)
    before=fingerprint(source)
    rows=flatten(source)
    expected=[{"portfolio_id":portfolio_id,"currency":currency,"instrument_id":k,"quantity":Decimal(q)} for k,q in specs]
    if type(rows) is not list or rows != expected or rows is source["positions"]:
        return False
    if len({id(row) for row in rows})!=len(rows): return False
    for row,p in zip(rows,source["positions"]):
        if type(row) is not dict or row is p or any(row[k] is not p[k] for k in p):
            return False
        if row["portfolio_id"] is not source["portfolio_id"] or row["currency"] is not source["currency"]:
            return False
    again=flatten(source)
    if rows is again or any(a is b for a,b in zip(rows,again)): return False
    for row in rows: row.clear()
    rows.clear()
    return fingerprint(source)==before and again==expected
specs=[[],[("FUND-A","0")],[("FUND-A","-0.000"),("fund-a","25.5"),(" FUND-A ","1e10000"),("FUND-B","1e-10000")]]
for currency in ("USD","EUR"):
    for ids in ("PORT-01"," port-01 "):
        for rows in specs:
            check("valid rows "+repr((ids,currency,rows)),lambda:valid(ids,currency,rows))
for bad in ([],None,(),"portfolio",UserDict(portfolio())):
    check("outer representation "+type(bad).__name__,lambda:expect(TypeError,bad))
for bad in (None,{},(),"positions",iter([])):
    check("positions representation "+type(bad).__name__,lambda:expect(TypeError,portfolio(bad) if bad is not None else change(portfolio(),"positions",None)))
for bad in ([],None,(),"position",UserDict(pos())):
    check("later position type "+type(bad).__name__,lambda:expect(TypeError,portfolio([pos(),bad])))
for field in portfolio():
    check("missing outer "+field,lambda:expect(ValueError,drop(portfolio(),field)))
check("extra outer",lambda:expect(ValueError,change(portfolio(),"extra",0)))
for field in pos():
    check("missing later "+field,lambda:expect(ValueError,portfolio([pos(),drop(pos("B"),field)])))
check("extra later",lambda:expect(ValueError,portfolio([pos(),change(pos("B"),"extra",0)])))
class Text(str):pass
class Quantity(Decimal):pass
for field,values in (("portfolio_id",(None,1,True,Text("PORT-01"))),("currency",(None,1,Text("USD")))):
    for bad in values:
        check("outer scalar "+field+" "+type(bad).__name__,lambda:expect(TypeError,change(portfolio(),field,bad)))
for field,values in (("instrument_id",(None,1,True,Text("B"))),("quantity",(None,1,True,1.0,"1",Quantity("1")))):
    for bad in values:
        check("inner scalar "+field+" "+type(bad).__name__,lambda:expect(TypeError,portfolio([pos(),change(pos("B"),field,bad)])))
for field,values in (("portfolio_id",(""," \t","\u00a0")),("currency",("usd","JPY"," USD"))):
    for bad in values:
        check("outer domain "+field+repr(bad),lambda:expect(ValueError,change(portfolio(),field,bad)))
for bad in (""," \t","\u00a0"):
    check("inner blank "+repr(bad),lambda:expect(ValueError,portfolio([pos(),pos(bad)])))
for amount in ("-1","-1e-10000","NaN","sNaN","Infinity","-Infinity"):
    check("invalid later quantity "+amount,lambda:expect(ValueError,portfolio([pos(),pos("B",amount)])))
for entries in ([pos(),pos()],[pos(),pos("FUND-A","7")],[pos(),pos("B"),pos()]):
    check("duplicate identity "+repr(entries),lambda:expect(ValueError,portfolio(entries)))
for bad in (portfolio([pos(),pos("B","sNaN")]),portfolio([pos(),pos()]),portfolio([pos(),drop(pos("B"),"quantity")])):
    before=fingerprint(bad)
    check("failure without source mutation",lambda:expect(ValueError,bad) and fingerprint(bad)==before)
# Independent boundary probes at both schema levels.
class ReplacingDict(dict):
    def __getitem__(self,k):
        return "EUR" if k=="currency" else Decimal("999") if k=="quantity" else super().__getitem__(k)
class HiddenList(list):
    def __iter__(self):
        return iter([pos("B")])
class MutatingList(list):
    def __iter__(self):
        self.append(pos("INJECTED"))
        return super().__iter__()
class PlainDict(dict):pass
class PlainList(list):pass
for obj in (ReplacingDict(portfolio()),PlainDict(portfolio()),portfolio([ReplacingDict(pos())]),portfolio([PlainDict(pos())]),portfolio(HiddenList([None])),portfolio(PlainList([pos()]))):
    check("exact nested containers "+type(obj).__name__+" "+repr(obj),lambda:expect(TypeError,obj))
mut=MutatingList([pos()])
before=list.copy(mut)
check("exact list rejects before mutation",lambda:expect(TypeError,portfolio(mut)) and list.copy(mut)==before)
class EquivalentKey:
    def __init__(self,key): self.key=key
    def __hash__(self): return hash(self.key)
    def __eq__(self,other): return self.key==other
for key in (Text("currency"),EquivalentKey("currency"),1):
    p=portfolio(); val=p.pop("currency");p[key]=val
    check("outer exact key "+type(key).__name__,lambda:expect(TypeError,p))
for key in (Text("quantity"),EquivalentKey("quantity"),1):
    p=pos("B"); val=p.pop("quantity");p[key]=val
    check("inner exact key "+type(key).__name__,lambda:expect(TypeError,portfolio([pos(),p])))
# Restrictive caller numerical state: no arithmetic or context mutation.
def ctx_signature(c):
    return (c.prec,c.rounding,c.Emin,c.Emax,c.capitals,c.clamp,dict(c.traps),dict(c.flags))
with localcontext() as c:
    c.prec=2;c.Emin=-2;c.Emax=2
    for signal in c.traps:c.traps[signal]=True
    for signal in c.flags:c.flags[signal]=True
    state=ctx_signature(c)
    check("native under restrictive caller context",lambda:native(loader.loadTestsFromTestCase(lab.TestNestedPortfolio)))
    check("native leaves context unchanged",lambda:ctx_signature(getcontext())==state)
    check("extreme and signed zero contexts",lambda:valid("PORT","EUR",specs[-1]) and ctx_signature(getcontext())==state)
    for q in ("NaN","sNaN","Infinity","-1e-10000"):
        check("restricted invalid "+q,lambda:expect(ValueError,portfolio([pos(),pos("B",q)])) and ctx_signature(getcontext())==state)
# Short-prompt execution, with design-only answers in README.
check("P2 missing vs empty",lambda:expect(ValueError,drop(portfolio(),"positions")) and flatten(portfolio([]))==[])
check("P3 missing inner id",lambda:expect(ValueError,portfolio([pos(),drop(pos("B"),"instrument_id")])))
check("P4 shallow source shared",lambda:(lambda p:copy(p)["positions"] is p["positions"])(portfolio()))
def repetition():
    p=pos();refs=[p]*3;refs[0]["quantity"]=Decimal("9")
    copied=deepcopy(refs)
    return all(r["quantity"]==Decimal("9") for r in refs) and copied[0] is copied[1] and copied[0] is not p
check("P5 repeated and deepcopy alias",repetition)
check("P6 compound lot identity",lambda:len({("P","FUND-A","L1"),("P","FUND-A","L2")})==2)
check("P7 parent table retains empty",lambda:(lambda p:flatten(p)==[] and p["portfolio_id"]=="PORT-01")(portfolio([])))
def tag_sharing():
    p={"tags":[{"label":"x"}]};q=p.copy();q["tags"][0]["label"]="y"
    return p["tags"][0]["label"]=="y"
check("P8 proposed tags sharing",tag_sharing)
print("TOTAL",passed+failed,"PASS",passed,"FAIL",failed)
sys.exit(bool(failed))
