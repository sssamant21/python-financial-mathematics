"""Exact listings and independent event ordering, grouping and schema probes."""
from pathlib import Path
from datetime import date, datetime, timezone
from decimal import Decimal, localcontext, getcontext
from contextlib import redirect_stdout, redirect_stderr
from collections import UserDict
from itertools import permutations, product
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
lab=types.ModuleType("cash_flow_schedule_lab")
sys.modules[lab.__name__]=lab
capture=io.StringIO()
with redirect_stdout(capture),redirect_stderr(capture):
    exec(blocks[-1],lab.__dict__)
assert not capture.getvalue()
print("LAB import silent")
normalize=lab.normalize_schedule
loader=unittest.TestLoader()
assert loader.loadTestsFromTestCase(lab.ScheduleTests).countTestCases()==7
def native(suite):
    result=unittest.TextTestRunner(stream=sys.stdout,verbosity=2).run(suite)
    return result.wasSuccessful() and not result.skipped
check("native seven together",lambda:native(loader.loadTestsFromTestCase(lab.ScheduleTests)))
for method in loader.getTestCaseNames(lab.ScheduleTests):
    check("native alone "+method,lambda:native(lab.ScheduleTests(method)))
def event(eid="A",day=date(2028,2,29),amount="0"):
    return {"event_id":eid,"payment_date":day,"amount":Decimal(amount)}
def schedule(entries,ccy="USD",sid="SCH"):
    return {"schedule_id":sid,"currency":ccy,"perspective":"investor","events":entries}
def change(v,k,x):
    v[k]=x
    return v
def drop(v,k):
    del v[k]
    return v
def fingerprint(v):
    if type(v) is dict:return (id(v),tuple((id(k),fingerprint(x)) for k,x in v.items()))
    if type(v) is list:return (id(v),tuple(fingerprint(x) for x in v))
    return (id(v),type(v),repr(v))
def independent(entries):
    remaining=entries[:]
    ordered=[]
    while remaining:
        chosen=0
        for i in range(1,len(remaining)):
            a,b=remaining[i],remaining[chosen]
            ad,bd=a["payment_date"].toordinal(),b["payment_date"].toordinal()
            if ad<bd or (ad==bd and a["event_id"]<b["event_id"]):chosen=i
        ordered.append(remaining.pop(chosen))
    days=[]
    for entry in ordered:
        day=entry["payment_date"]
        if day not in days:days.append(day)
    return ordered,{d:[e for e in ordered if e["payment_date"]==d] for d in days}
def valid(entries,ccy,sid="SCH"):
    src=schedule(entries,ccy,sid)
    before=fingerprint(src)
    ordered,groups=independent(entries)
    result=normalize(src)
    n,g=result
    expected={"schedule_id":sid,"currency":ccy,"perspective":"investor","events":ordered}
    if type(result) is not tuple or type(n) is not dict or type(g) is not dict:return False
    if n!=expected or g!=groups or list(g)!=list(groups):return False
    if n is src or type(n["events"]) is not list or n["events"] is entries:return False
    all_mut=[n,n["events"],g,*g.values(),*n["events"],*(r for group in g.values() for r in group)]
    if any(type(group) is not list for group in g.values()):return False
    if len({id(x) for x in all_mut})!=len(all_mut):return False
    source_ids={id(src),id(entries),*(id(e) for e in entries)}
    if any(id(x) in source_ids for x in all_mut):return False
    for actual,original in zip(n["events"],ordered):
        if type(actual) is not dict or any(actual[k] is not original[k] for k in original):return False
    for day,group in g.items():
        for actual,original in zip(group,groups[day]):
            if type(actual) is not dict or any(actual[k] is not original[k] for k in original):return False
    if any(n[k] is not src[k] for k in ("schedule_id","currency","perspective")):return False
    again=normalize(src)
    second=[again[0],again[0]["events"],again[1],*again[1].values(),*again[0]["events"],*(r for group in again[1].values() for r in group)]
    if {id(x) for x in all_mut} & {id(x) for x in second}:return False
    for r in n["events"]:r.clear()
    if g!=groups:return False
    for group in g.values():
        for r in group:r.clear()
        group.clear()
    n["events"].clear();n.clear();g.clear()
    return fingerprint(src)==before and again==(expected,groups)
ids=("A","a","B")
dates=(date(2027,12,31),date(2028,2,29))
values=("-100","0","-0.000","0.25","100")
states=tuple(product(dates,values))
grid=0
for n in range(4):
    for keys in permutations(ids,n):
        for assignment in product(states,repeat=n):
            entries=[event(k,d,q) for k,(d,q) in zip(keys,assignment)]
            for ccy in ("USD","EUR"):
                check("grid "+repr((entries,ccy)),lambda:valid(entries,ccy),quiet=True)
                grid+=1
print("GRID",grid)
special=[event("a",date.max,"1e10000"),event("A",date.min,"-1e10000"),event("B",date(2000,2,29),"1e-10000"),event("X",date(2000,2,29),"-1e-10000"),event("C",date(2000,2,29),"-0.000")]
check("date extremes, leap day, extreme signed values",lambda:valid(special,"EUR","S-1"))
check("internal whitespace and case preserved",lambda:valid([event("A B"),event("AB"),event("a b")],"USD","S 1"))
for bad in (None,[],(),"schedule",UserDict(schedule([]))):
    check("outer "+type(bad).__name__,lambda:reject(TypeError,lambda:normalize(bad)))
for bad in (None,{},(),"events",iter([])):
    check("event list "+type(bad).__name__,lambda:reject(TypeError,lambda:normalize(schedule(bad))))
for bad in (None,[],(),"row",UserDict(event())):
    check("later event "+type(bad).__name__,lambda:reject(TypeError,lambda:normalize(schedule([event("B"),bad]))))
for key in schedule([]):
    check("missing outer "+key,lambda:reject(ValueError,lambda:normalize(drop(schedule([]),key))))
check("extra outer",lambda:reject(ValueError,lambda:normalize({**schedule([]),"extra":1})))
for key in event():
    check("missing inner "+key,lambda:reject(ValueError,lambda:normalize(schedule([event("B"),drop(event(),key)]))))
check("extra inner",lambda:reject(ValueError,lambda:normalize(schedule([event("B"),{**event(),"extra":1}]))))
class Text(str):pass
class Quantity(Decimal):pass
class Day(date):pass
for field,values in (("schedule_id",(None,1,True,Text("SCH"))),("currency",(None,1,Text("USD"))),("perspective",(None,1,Text("investor")))):
    for bad in values:
        check("metadata type "+field+" "+type(bad).__name__,lambda:reject(TypeError,lambda:normalize(change(schedule([]),field,bad))))
for field,values in (("schedule_id",(""," S","S ","\u00a0")),("currency",("usd","GBP"," USD")),("perspective",("issuer","Investor"," investor"))):
    for bad in values:
        check("metadata domain "+field+repr(bad),lambda:reject(ValueError,lambda:normalize(change(schedule([]),field,bad))))
for field,values in (("event_id",(None,1,True,Text("A"))),("payment_date",(None,"2028-02-29",1,datetime(2028,2,29),datetime(2028,2,29,tzinfo=timezone.utc),Day(2028,2,29))),("amount",(None,1,True,1.0,"1",Quantity("1")))):
    for bad in values:
        check("event scalar "+field+" "+type(bad).__name__,lambda:reject(TypeError,lambda:normalize(schedule([event("B"),change(event(),field,bad)]))))
for bad in (""," A","A "," ","\u00a0"):
    check("bad event ID "+repr(bad),lambda:reject(ValueError,lambda:normalize(schedule([event(bad)]))))
for bad in ("NaN","sNaN","Infinity","-Infinity"):
    src=schedule([event("B"),event("A",amount=bad)]);before=fingerprint(src)
    check("nonfinite later "+bad,lambda:reject(ValueError,lambda:normalize(src)) and fingerprint(src)==before)
for events in ([event(),event()],[event(),event(day=date(2029,1,1),amount="99")],[event(),event("B"),event(amount="-99")]):
    src=schedule(events);before=fingerprint(src)
    check("duplicate identity "+repr(events),lambda:reject(ValueError,lambda:normalize(src)) and fingerprint(src)==before)
class ReplacingDict(dict):
    def __getitem__(self,k):
        return "EUR" if k=="currency" else Decimal("999") if k=="amount" else super().__getitem__(k)
class PlainDict(dict):pass
class PlainList(list):pass
class HiddenList(list):
    def __iter__(self):return iter([event("B")])
class MutatingList(list):
    def __iter__(self):
        self.append(event("INJECTED"))
        return super().__iter__()
for label,bad in (("outer plain",PlainDict(schedule([]))),("outer substituting",ReplacingDict(schedule([]))),
                  ("plain events",schedule(PlainList([event()]))),("hidden events",schedule(HiddenList([None]))),
                  ("plain event",schedule([PlainDict(event())])),("substituting event",schedule([ReplacingDict(event())]))):
    check("exact "+label,lambda:reject(TypeError,lambda:normalize(bad)))
mut=MutatingList([event()]);before=list.copy(mut)
check("mutating list rejected before mutation",lambda:reject(TypeError,lambda:normalize(schedule(mut))) and list.copy(mut)==before)
class EquivalentKey:
    def __init__(self,key):self.key=key
    def __hash__(self):return hash(self.key)
    def __eq__(self,other):return self.key==other
for key in (Text("currency"),EquivalentKey("currency"),1):
    src=schedule([]);v=src.pop("currency");src[key]=v
    check("exact outer key "+type(key).__name__,lambda:reject(TypeError,lambda:normalize(src)))
for key in (Text("amount"),EquivalentKey("amount"),1):
    row=event("A");v=row.pop("amount");row[key]=v
    check("exact inner key "+type(key).__name__,lambda:reject(TypeError,lambda:normalize(schedule([event("B"),row]))))
def ctx(c):
    return (c.prec,c.rounding,c.Emin,c.Emax,c.capitals,c.clamp,dict(c.traps),dict(c.flags))
with localcontext() as c:
    c.prec=2;c.Emin=-2;c.Emax=2
    for sig in c.traps:c.traps[sig]=True
    for sig in c.flags:c.flags[sig]=True
    before=ctx(c)
    check("native constrained context",lambda:native(loader.loadTestsFromTestCase(lab.ScheduleTests)))
    check("native context unchanged",lambda:ctx(getcontext())==before)
    check("extreme signed values unchanged",lambda:valid(special,"USD") and ctx(getcontext())==before)
    for q in ("NaN","sNaN","Infinity","-Infinity"):
        check("constrained nonfinite "+q,lambda:reject(ValueError,lambda:normalize(schedule([event(amount=q)]))) and ctx(getcontext())==before)
# Local exercise evidence; parsing is a distinct ingestion boundary.
first=date(2027,1,15)
sample=lab.sample_schedule()
check("P1 same-date separate identities",lambda:[r["event_id"] for r in normalize({**sample,"events":[*sample["events"],event("E-4",first,"20")]})[1][first]]==["E-0","E-4"])
check("P2 date not identity",lambda:len(normalize(schedule([event("A"),event("B")]))[1][dates[1]])==2)
check("P3 EUR metadata only",lambda:normalize({**sample,"currency":"EUR"})[0]["events"]==normalize(sample)[0]["events"] and normalize({**sample,"currency":"EUR"})[0]["currency"]=="EUR")
check("P4 numeric ID",lambda:reject(TypeError,lambda:normalize(schedule([change(event(),"event_id",1)]))))
check("P4 extra field",lambda:reject(ValueError,lambda:normalize(schedule([{**event(),"extra":1}]))))
def parse_day(text):
    if type(text) is not str:raise TypeError("date text")
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}",text) is None:raise ValueError("date format")
    return date.fromisoformat(text)
check("P5 leap day and boundary",lambda:parse_day("2028-02-29")==date(2028,2,29) and parse_day("0001-01-01")==date.min)
for bad in ("2027-02-29","2028-02-30"," 2028-02-29","2028-02-29 ","20280229","2028-W09-2","2028-2-29","２０２８-02-29","2028-02-29\n"):
    check("P5 reject date "+repr(bad),lambda:reject(ValueError,lambda:parse_day(bad)))
check("P5 reject non-string",lambda:reject(TypeError,lambda:parse_day(date(2028,2,29))))
# P6 status identity, P7 netting, P8 time convention: design answers in README.
expected=normalize(sample)
for entries in permutations(sample["events"]):
    check("P9 permutation",lambda:normalize({**sample,"events":list(entries)})==expected,quiet=True)
print("P9 PERMUTATIONS",24)
print("TOTAL",passed+failed,"PASS",passed,"FAIL",failed)
sys.exit(bool(failed))
