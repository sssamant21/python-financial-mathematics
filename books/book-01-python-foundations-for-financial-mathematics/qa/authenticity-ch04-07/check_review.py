"""Exact listings, bounded comprehension oracle, and separate exercise variants."""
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
assert len(blocks)==6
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
    try: fn()
    except kind:return True
    except Exception as exc:
        print("unexpected exception",type(exc).__name__)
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
lab=types.ModuleType("comprehensions_lab")
sys.modules[lab.__name__]=lab
capture=io.StringIO()
with redirect_stdout(capture),redirect_stderr(capture):
    exec(blocks[-1],lab.__dict__)
assert not capture.getvalue()
print("LAB import silent")
build=lab.build_active_views
loader=unittest.TestLoader()
assert loader.loadTestsFromTestCase(lab.ComprehensionTests).countTestCases()==7
def native(suite):
    result=unittest.TextTestRunner(stream=sys.stdout,verbosity=2).run(suite)
    return result.wasSuccessful() and not result.skipped
check("native seven together",lambda:native(loader.loadTestsFromTestCase(lab.ComprehensionTests)))
for method in loader.getTestCaseNames(lab.ComprehensionTests):
    check("native alone "+method,lambda:native(lab.ComprehensionTests(method)))
def row(key="A",q="0"):
    return {"instrument_id":key,"quantity":Decimal(q)}
def fingerprint(value):
    if type(value) is dict:
        return (id(value),tuple((id(k),fingerprint(v)) for k,v in value.items()))
    if type(value) is list:
        return (id(value),tuple(fingerprint(v) for v in value))
    return (id(value),type(value),repr(value))
def valid(specs,fn=build,include_zero=False):
    source=[row(*s) for s in specs]
    before=fingerprint(source)
    expected=[]
    lookup={}
    for entry in source:
        q=entry["quantity"]
        if q > 0 or (include_zero and q==0):
            expected.append({"instrument_id":entry["instrument_id"],"quantity":q})
            lookup[entry["instrument_id"]]=q
    result=fn(source)
    rows,by_id=result
    if type(result) is not tuple or type(rows) is not list or type(by_id) is not dict:return False
    if rows!=expected or by_id!=lookup or list(by_id)!=list(lookup):return False
    if rows is source or len({id(r) for r in rows})!=len(rows):return False
    originals={r["instrument_id"]:r for r in source}
    for r in rows:
        old=originals[r["instrument_id"]]
        if type(r) is not dict or r is old or any(r[k] is not old[k] for k in old):return False
        if by_id[r["instrument_id"]] is not old["quantity"]:return False
    again=fn(source)
    if rows is again[0] or by_id is again[1] or any(a is b for a,b in zip(rows,again[0])):return False
    for r in rows:r.clear()
    rows.clear();by_id.clear()
    return fingerprint(source)==before and again==(expected,lookup)
keys=("A","a","B")
amounts=("0","-0.000","0.25","1e10000","1e-10000")
grid=0
for n in range(4):
    for ids in permutations(keys,n):
        for qs in product(amounts,repeat=n):
            specs=list(zip(ids,qs))
            check("bounded loop oracle "+repr(specs),lambda:valid(specs),quiet=True)
            grid+=1
print("GRID",grid)
for invalid in (None,{},(),"positions",iter([])):
    check("outer "+type(invalid).__name__,lambda:reject(TypeError,lambda:build(invalid)))
for invalid in (None,[],(),"row",UserDict(row())):
    check("later row "+type(invalid).__name__,lambda:reject(TypeError,lambda:build([row("B","1"),invalid])))
for field in ("instrument_id","quantity"):
    bad=row("B");del bad[field]
    check("missing "+field,lambda:reject(ValueError,lambda:build([row("A","1"),bad])))
check("extra field",lambda:reject(ValueError,lambda:build([row(),{**row("B"),"extra":1}])))
class Text(str):pass
class Quantity(Decimal):pass
for field,values in (("instrument_id",(None,1,True,Text("B"))),("quantity",(None,True,1,1.5,"2",Quantity("2")))):
    for bad in values:
        check("scalar "+field+" "+type(bad).__name__,lambda:reject(TypeError,lambda:build([row("A","1"),{**row("B"),field:bad}])))
for invalid in (""," A","A "," ","\u00a0","\tB","B\n"):
    check("ID domain "+repr(invalid),lambda:reject(ValueError,lambda:build([row(invalid,"0")])))
check("internal whitespace accepted",lambda:valid([("A B","1"),("AB","2")]))
for q in ("NaN","sNaN","Infinity","-Infinity","-0.01","-1e-10000"):
    check("invalid final quantity "+q,lambda:reject(ValueError,lambda:build([row("A","1"),row("B",q)])))
for entries in ([row("A","0"),row("A","0")],[row("A","0"),row("A","1")],[row("A","1"),row("A","0")],[row("A","1"),row("B","0"),row("A","2")]):
    check("duplicate "+repr(entries),lambda:reject(ValueError,lambda:build(entries)))
for src in ([row("A","1"),row("B","NaN")],[row("A","1"),row("A","0")],[row("A","1"),row(" B","0")]):
    before=fingerprint(src)
    check("invalid later preserves source",lambda:reject(ValueError,lambda:build(src)) and fingerprint(src)==before)
class ReplacingDict(dict):
    def __getitem__(self,k):
        return Decimal("999") if k=="quantity" else super().__getitem__(k)
class PlainDict(dict):pass
class PlainList(list):pass
class HiddenList(list):
    def __iter__(self):return iter([row("B","1")])
class MutatingList(list):
    def __iter__(self):
        self.append(row("INJECTED","1"))
        return super().__iter__()
for label,bad in (("plain list",PlainList([row()])),("hidden list",HiddenList([None])),
                  ("plain row",[PlainDict(row())]),("replacing row",[ReplacingDict(row())])):
    check("exact "+label,lambda:reject(TypeError,lambda:build(bad)))
mut=MutatingList([row()])
before=list.copy(mut)
check("mutating list rejected without mutation",lambda:reject(TypeError,lambda:build(mut)) and list.copy(mut)==before)
class EquivalentKey:
    def __init__(self,key):self.key=key
    def __hash__(self):return hash(self.key)
    def __eq__(self,other):return self.key==other
for key in (Text("quantity"),EquivalentKey("quantity"),1):
    bad=row("B");val=bad.pop("quantity");bad[key]=val
    check("exact field key "+type(key).__name__,lambda:reject(TypeError,lambda:build([row("A","1"),bad])))
def ctx(c):
    return (c.prec,c.rounding,c.Emin,c.Emax,c.capitals,c.clamp,dict(c.traps),dict(c.flags))
with localcontext() as c:
    c.prec=2;c.Emin=-2;c.Emax=2
    for sig in c.traps:c.traps[sig]=True
    for sig in c.flags:c.flags[sig]=True
    before=ctx(c)
    check("native constrained context",lambda:native(loader.loadTestsFromTestCase(lab.ComprehensionTests)))
    check("context unchanged native",lambda:ctx(getcontext())==before)
    check("constrained extreme and signed zero",lambda:valid([("A","1e10000"),("a","1e-10000"),("B","-0.000")]) and ctx(getcontext())==before)
    for q in ("sNaN","NaN","Infinity","-1e-10000"):
        check("constrained invalid "+q,lambda:reject(ValueError,lambda:build([row("A","1"),row("B",q)])) and ctx(getcontext())==before)
# Nine local prompts. Exercise variants are intentionally separate from primary lab.
check("P1 loop equivalence",lambda:scope["positive"]==scope["positive_loop"])
check("P2 active IDs",lambda:[r["instrument_id"] for r in build(lab.sample_positions())[0]]==["BOND-A","ETF-B"])
# Exercise-only inclusive-zero variant: exact function body with two predicates changed.
variant=blocks[-1].split("def sample_positions()",1)[0]
assert variant.count("if quantity > 0")==2
variant=variant.replace("if quantity > 0","if quantity >= 0")
inclusive={}
exec(variant,inclusive)
check("P3 include zeros both views",lambda:valid([("A","-0.000"),("B","1"),("C","0")],inclusive["build_active_views"],True))
check("P3 empty and duplicate unchanged",lambda:valid([],inclusive["build_active_views"],True) and reject(ValueError,lambda:inclusive["build_active_views"]([row(),row()])))
check("P4 overwrites not recoverable",lambda:scope["last_value"]=={"BOND-A":Decimal("2")} and len(scope["repeated"])==2)
check("P5 case distinct & normalized collision",lambda:valid([("A","1"),("a","2")]) and len({"A".upper(),"a".upper()})==1)
# Scoped exercise extension: exact plain dict rows and lists of immutable string tags.
def tag_views(entries):
    if type(entries) is not list:raise TypeError("exercise list")
    projected=[];tags={}
    for entry in entries:
        if type(entry) is not dict or any(type(k) is not str for k in entry):raise TypeError("exercise row")
        if set(entry)!={"instrument_id","quantity","tags"}:raise ValueError("exercise schema")
        ts=entry["tags"]
        if type(ts) is not list or any(type(t) is not str for t in ts):raise TypeError("exercise tags")
        projected.append({"instrument_id":entry["instrument_id"],"quantity":entry["quantity"]})
    rows,lookup=build(projected) # validates all IDs and quantities first
    for entry in entries:tags[entry["instrument_id"]]=entry["tags"]
    return [{**r,"tags":tags[r["instrument_id"]].copy()} for r in rows],lookup
def tags_probe():
    src=[{**row("A","1"),"tags":["bond"]},{**row("B","1"),"tags":["bond"]}]
    shallow=src[0].copy()
    assert shallow["tags"] is src[0]["tags"]
    rows,lookup=tag_views(src);rows[0]["tags"].append("changed")
    return src[0]["tags"]==["bond"] and rows[1]["tags"]==["bond"] and list(lookup)==["A","B"]
check("P6 explicit tag list copy",tags_probe)
check("P6 reject nonstring tag",lambda:reject(TypeError,lambda:tag_views([{**row(),"tags":[{}]}])))
# Exercise-only multi-portfolio group API over known (portfolio ID, rows) pairs.
def multi_views(groups):
    output={}
    seen=set()
    for pid,entries in groups:
        if type(pid) is not str or not pid or pid.strip()!=pid:raise ValueError("exercise portfolio identity")
        if pid in seen:raise ValueError("duplicate portfolio")
        seen.add(pid)
        _,lookup=build(entries)
        for instrument,q in lookup.items():output[(pid,instrument)]=q
    return output
check("P7 same instrument different portfolios",lambda:multi_views([("P1",[row("A","1")]),("P2",[row("A","2")])])=={("P1","A"):Decimal("1"),("P2","A"):Decimal("2")})
check("P7 duplicate within portfolio",lambda:reject(ValueError,lambda:multi_views([("P1",[row("A","0"),row("A","2")])])))
check("P7 duplicate parent",lambda:reject(ValueError,lambda:multi_views([("P1",[]),("P1",[])])))
check("P8 invalid zero final row",lambda:reject(ValueError,lambda:build([row("A","1"),row(" B","0")])))
# P9 design/explanation: explicit validation loop makes indexed errors and seen state legible.
print("TOTAL",passed+failed,"PASS",passed,"FAIL",failed)
sys.exit(bool(failed))
