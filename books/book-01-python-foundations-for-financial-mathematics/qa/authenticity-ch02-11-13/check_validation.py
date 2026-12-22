"""Controlled execution of chapter 2.11/2.12 and complete companion answers.
Usage: python check_validation.py CHAPTER_DIR [--answers]
No external data or third-party dependencies. Fresh scope except explicit reuse probes.
"""
import ast
import contextlib
from decimal import Decimal as D, localcontext, InvalidOperation, FloatOperation
from fractions import Fraction as F
from pathlib import Path
import hashlib
import io
import platform
import re
import sys

root=Path(sys.argv[1])
docs={i:next(root.glob(f"2.{i:02}-*.md")).read_text() for i in (11,12,13)}
docs["answers"]=(root/"solutions/2.13-solutions-and-reference-implementations.md").read_text()
def blocks(s): return re.findall(r"^\x60{3}python\n(.*?)^\x60{3}[ \t]*$",s,re.M|re.S)
checks=[]
runs=[]
def check(label,actual,expected):
    ok=actual==expected
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {label}: {actual!r} expected {expected!r}")
def approx(label,actual,expected):
    err=abs(F(actual)-expected)
    check(label+" within fractional bound",err<=max(F(1),abs(expected))*F(1,10**26),True)
def execute(section,index,inputs=None,overrides=None,scope=None,trap=()):
    src=blocks(docs[section])[index-1]
    scope={"Decimal":D} if scope is None else scope
    scope.update(inputs or {})
    tree=ast.parse(src)
    if overrides:
        found=set()
        for node in tree.body:
            if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
                name=node.targets[0].id
                if name in overrides:
                    node.value=ast.parse(overrides[name],mode="eval").body
                    found.add(name)
        assert found==set(overrides),(section,index,found,overrides)
    out=io.StringIO()
    error=None
    with contextlib.redirect_stdout(out),localcontext() as ctx:
        ctx.prec=28
        for signal,value in trap:ctx.traps[signal]=value
        try:
            exec(compile(ast.fix_missing_locations(tree),f"source:{section}/{index}","exec"),scope)
        except (InvalidOperation,FloatOperation,NameError,TypeError,ValueError) as exc:
            error=type(exc).__name__
    runs.append((section,index))
    print(f"SOURCE {section}/{index} sha256={hashlib.sha256(src.encode()).hexdigest()} inputs={inputs!r} overrides={overrides!r} error={error} stdout={out.getvalue()!r}")
    return scope,out.getvalue(),error
def output(index,inputs=None,expect="",overrides=None):
    s,o,e=execute(11,index,inputs,overrides)
    check(f"2.11 listing {index} stdout",o.strip(),expect)
    check(f"2.11 listing {index} exception",e,None)
    return s
def closed(p,c,r,n):
    p,c,r=map(F,(p,c,r));growth=1+r
    return p*growth**n+c*(n if r==0 else (growth**n-1)/r)
def project(override=None,positions=True):
    s,o,e=execute(12,1,overrides=override)
    check("project exception",e,None)
    if e:return s
    if s["errors"]:
        check("invalid shared inputs do not enter projection","results" in s,False)
        return s
    p,c,t,h=(s[k] for k in ("initial_investment","annual_contribution","target_balance","maximum_years"))
    rates=s["return_scenarios"]
    good=[(i,r) for i,r in enumerate(rates,1) if type(r) is D and r.is_finite() and r>-1 and len(r.as_tuple().digits)<=100 and -100<=r.as_tuple().exponent<=100]
    check("accepted rate order",[row["annual_return"] for row in s["results"]],[r for _,r in good])
    check("rejected index",[row["scenario_number"] for row in s["rejections"]],[i for i in range(1,len(rates)+1) if i not in [j for j,_ in good]])
    check("all counts", (s["total_scenarios"],s["evaluated_scenarios"],s["rejected_scenarios"]),(len(rates),len(good),len(rates)-len(good)))
    reached=0
    for row,(i,r) in zip(s["results"],good):
        year=next((n for n in range(h+1) if closed(p,c,r,n)>=F(t)),None)
        reached+=year is not None
        check("first crossing "+str(r),row["target_year"],year)
        approx("ending balance "+str(r),row["ending_balance"],closed(p,c,r,h if year is None else year))
        if positions:
            check("accepted original scenario ID",row.get("scenario_number"),i)
            check("accepted exact rate and ID report",f"Scenario: {i}\nReturn: {r:.1%} (exact decimal rate: {r})" in o,True)
    check("target counts",(s["target_reached_scenarios"],s["target_not_reached_scenarios"]),(reached,len(good)-reached))
    return s
print("ENV",platform.python_version(),platform.platform())
output(1)
output(2)
s=output(3,{"principal":D(100),"annual_rate":D(".05"),"years":2})
approx("future value",s["future_value"],F(441,4))
for v,msg in [(None,"Annual rate is required."),(D(0),"")]:output(4,{"annual_rate":v},msg)
output(5)
for v in (D("NaN"),D("sNaN"),D("Infinity"),D("-Infinity"),D(0)):output(6,{"annual_rate":v},"" if v.is_finite() else "Annual rate must be finite.")
for v in (D(-1),D(0),D(1)):output(7,{"annual_contribution":v},"Annual contribution cannot be negative." if v<0 else "")
for v in (D(-1),D("-.999"),D(0)):output(8,{"annual_return":v},"Annual return must exceed -100% for this model." if v<=-1 else "")
for v in (True,1,"2",2.5):output(9,{"years":v},"" if type(v) is int else "Years must be an integer.")
for v in (100,101):output(10,{"years":v},"Projection exceeds the supported model horizon." if v>100 else "")
for r,g in ((D(".08"),D(".03")),(D(".03"),D(".03")),(D(".02"),D(".03"))):output(11,{"discount_rate":r,"growth_rate":g},"Discount rate must exceed growth rate for this model." if r<=g else "")
output(12,expect="Missing cash flow.")
for v in (None,D(0),D(3)):
    s=output(13,{"annual_contribution":v})
    check("default only missing",s["annual_contribution"],D(0) if v is None else v)
for i,expected,key,invalid in [(14,closed(50000,0,".07",20),"balance",{"years":"True"}),(15,F(2060000),"terminal_value",{"discount_rate":"Decimal('NaN')"})]:
    s,o,e=execute(11,i);check("valid input errors",s["errors"],[]);check("valid arithmetic",e,None);approx(key,s[key],expected)
    s,o,e=execute(11,i,overrides=invalid,scope=s);check("reuse rejected",bool(s["errors"]),True);check("reuse invalidated "+key,s.get(key),None);check("invalid input no calculation exception",e,None)
for k,v in [("initial_investment","'100'"),("initial_investment","Decimal('sNaN')"),("initial_investment","Decimal('0')"),("years","0"),("years","101"),("annual_return","Decimal('-1')"),("annual_return","None")]:
    s,o,e=execute(11,14,overrides={k:v});check("projection rejection "+k,(bool(s["errors"]),e),(True,None))
for k,v in [("terminal_year_cash_flow","Decimal('0')"),("growth_rate","Decimal('-1')"),("discount_rate","Decimal('.03')"),("growth_rate","'3%'"),("discount_rate","Decimal('Infinity')")]:
    s,o,e=execute(11,15,overrides={k:v});check("TV rejection "+k,(bool(s["errors"]),e),(True,None))
s,o,e=execute(11,16);check("dataset counts",(s["processed"],s["missing"],s["non_finite"],s["wrong_representation"],e),(4,1,0,0,None))
s,o,e=execute(11,16,overrides={"cash_flows":"[Decimal('0'),Decimal('-3'),None,Decimal('sNaN'),Decimal('Infinity'),True,'4']"});check("mixed dataset",(s["processed"],s["missing"],s["non_finite"],s["wrong_representation"],e),(2,1,2,2,None))
s,o,e=execute(11,16,overrides={"cash_flows":"None"});check("bad container",(o.strip(),e),("Cash flows must be a list or tuple.",None))
for text,expect in [(" 0.075 ","Accepted annual rate: 7.50%"),("NaN","Annual rate must be finite."),("-1","Rate is outside the permitted domain for this model.")]:
    s,o,e=execute(11,17,overrides={"raw_rate":repr(text)},scope={})
    check("standalone conversion",(o.strip(),e),(expect,None))
for trap in (True,False):
    s,o,e=execute(11,17,overrides={"raw_rate":repr("invalid")},trap=((InvalidOperation,trap),))
    check("malformed text policy",(o.strip(),e),("", "InvalidOperation") if trap else ("Annual rate must be finite.",None))
project()
project({"return_scenarios":"[Decimal('0.0501'), None, Decimal('0.0502'), Decimal('-0.9999'), Decimal('0.0501')]"})
project({"return_scenarios":"[Decimal('0'), Decimal('0.04'), Decimal('NaN')]","target_balance":"Decimal('25000')"})
project({"return_scenarios":"[Decimal('0')]","maximum_years":"14"})
project({"return_scenarios":"[Decimal('0')]","maximum_years":"15"})
project({"return_scenarios":"[]"})
project({"maximum_years":"True"})
project({"initial_investment":"Decimal('sNaN')"})
project({"annual_contribution":"'-1'"})
project({"return_scenarios":"[Decimal('1e101'), Decimal('-1'), Decimal('NaN'), Decimal('0')]"})
project({"initial_investment":"Decimal('30000')","annual_contribution":"Decimal('6000')","target_balance":"Decimal('150000')","maximum_years":"25","return_scenarios":"[Decimal('.02'),Decimal('.04'),Decimal('.06'),Decimal('.08'),Decimal('NaN'),Decimal('-1.10')]"})
if "--answers" in sys.argv:
    exec((Path(__file__).parent/"check_answers.py").read_text())
print(f"TOTAL {sum(checks)}/{len(checks)} predicates; {len(runs)} executions, {len(set(runs))} distinct listings")
sys.exit(not all(checks))
