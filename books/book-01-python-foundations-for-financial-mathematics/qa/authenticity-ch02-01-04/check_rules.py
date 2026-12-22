"""Review exact Chapter 2 decision listings, with explicit prerequisite inputs.
Usage: python check_rules.py chapter-02
"""
import ast
import contextlib
from decimal import Decimal as D, InvalidOperation, Inexact, localcontext
from fractions import Fraction as F
import hashlib
import io
import itertools
from pathlib import Path
import platform
import re
import sys

root = Path(sys.argv[1])
files = {i: next(root.glob(f"2.{i:02}-*.md")) for i in range(1,5)}
files["answers"] = root/"solutions/2.13-solutions-and-reference-implementations.md"
docs = {i:p.read_text() for i,p in files.items()}
def blocks(s):
    return re.findall(r"^```python\n(.*?)^```[ \t]*$",s,re.M|re.S)
results = []
executions = []
def check(label,actual,expected):
    ok = actual == expected
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {label}: actual={actual!r} expected={expected!r}")
def execute(section,index,inputs=None,override=None,ns=None):
    code = blocks(docs[section])[index-1]
    scope = {"Decimal":D} if ns is None else ns
    scope.update(inputs or {})
    tree = ast.parse(code)
    if override:
        # Only replace explicit top-level fixture assignments; preserve all logic.
        replaced = set()
        for node in tree.body:
            if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
                name = node.targets[0].id
                if name in override:
                    value=override[name]
                    node.value=ast.parse("Decimal("+repr(str(value))+")" if isinstance(value,D) else repr(value),mode="eval").body
                    replaced.add(name)
        assert replaced==set(override),(section,index,replaced,override)
    out=io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(ast.fix_missing_locations(tree),f"{section}/{index}","exec"),scope)
    executions.append((section,index))
    print(f"SOURCE {section}/{index} sha256={hashlib.sha256(code.encode()).hexdigest()} prerequisites={inputs!r} overrides={override!r} stdout={out.getvalue()!r}")
    return scope,out.getvalue().strip()
def vals(section,index,names,expected,inputs=None,override=None):
    ns,_ = execute(section,index,inputs,override)
    check(f"{section}/{index} {names} fixture={inputs or override}",tuple(ns.get(k,"<unassigned>") for k in names),expected)
    return ns
print("ENV",platform.python_version(),platform.platform())
with localcontext() as ctx:
    ctx.prec=28
    for index,key,expected in [(3,"has_sufficient_balance",True),(4,"meets_requirement",True),(5,"meets_requirement",True),(12,"meets_requirement",True),(13,"is_within_limit",True),(17,"is_valid_balance",False)]:
        vals(1,index,(key,),(expected,))
    for i,p,s in [(6,8000,9200),(9,5000,5750)]:
        vals(1,i,("profit_loss","is_profitable"),(D(s-p),s>p))
    for value,expected in [("-0.01",(False,True,False)),("-0",(False,False,True)),("0.01",(True,False,False))]:
        vals(1,10,("is_profitable","is_loss","is_break_even"),expected,{"profit_loss":D(value)})
    for i,expected in [(2,"<class 'bool'>\n<class 'str'>"),(15,"False\nTrue\nFalse\nTrue"),(16,"False\nTrue")]:
        _,out=execute(1,i);check(f"2.1/{i} stdout",out,expected)
    for sec,index in [(1,11),(2,3),(4,23)]:
        for diff,expected in [(0,True),(9,True),(10,True),(11,False),(-11,False)]:
            a=D("1000.000");b=D(1000)+D(diff)/1000
            vals(sec,index,("difference","is_reconciled"),(D(abs(diff))/1000,expected),override={"system_a":a,"system_b":b})
    for balance,expected in [("24999.99",False),("25000",True),("25000.01",True)]:
        vals(2,13,("meets_minimum_balance",),(expected,),{"balance":D(balance)})
    for rate,expected in [(".019",False),(".020",True),(".060",True),(".100",True),(".101",False)]:
        vals(2,9,("is_within_range",),(expected,),override={"rate":D(rate)})
    for invested,profit,expected in [("0","500",False),("10000","500",True),("10000","499.99",False)]:
        vals(2,7,("meets_target",),(expected,),override={"initial_investment":D(invested),"profit_loss":D(profit)})
    for i,expected in [(6,"100\n100")]:
        _,out=execute(2,i);check("2.2 operand-returning transcript",out,expected)
    vals(2,5,("meets_model_requirements",),(True,))
    vals(2,11,("is_supported_currency",),(False,),override={"currency":"JPY"})
    vals(2,12,("is_finite_rate",),(False,))
    # Fully enumerate the 8 logical combinations using integer-derived monetary fixtures.
    for exposure,unreconciled,material in itertools.product((False,True),repeat=3):
        expected=(exposure,unreconciled,material) in {(True,False,False),(True,False,True),(True,True,False),(True,True,True),(False,True,True)}
        vals(2,8,("requires_review",),(expected,),{"exceeds_limit":exposure,"is_unreconciled":unreconciled,"is_material":material})
        vals(4,28,("requires_review",),(expected,),{"exposure":D(101 if exposure else 100),"exposure_limit":D(100),"difference":D(".011" if unreconciled else ".010"),"tolerance":D(".010"),"amount":D(10000 if material else "9999.99"),"materiality_threshold":D(10000)})
    for balance,expected in [("9999.99","Minimum Balance Not Satisfied"),("10000","Minimum Balance Satisfied"),("10000.01","Minimum Balance Satisfied")]:
        vals(3,5,("status",),(expected,),{"balance":D(balance),"minimum_balance":D(10000)})
    for pl,expected in [("-1","Loss"),("0","Break-even"),("1","Profit")]:
        vals(3,2,("classification",),(expected,),{"profit_loss":D(pl)})
    for rate,expected in [(".049","Below Target"),(".050","Target"),(".099","Target"),(".100","High"),(".149","High"),(".150","Exceptional"),(".200","Exceptional")]:
        for sec,index in [(3,9),(4,12),(4,13),(4,27)]:
            vals(sec,index,("classification",),(expected,),{"return_rate":D(rate)})
    vals(3,16,("return_rate",),(None,))
    vals(3,16,("return_rate",),(D(".05"),),override={"initial_investment":D(10000)})
    # Reuse the same state to demonstrate stale flags after changing rates.
    ns={"Decimal":D}
    for rate,expected in [(".12",(True,True)),(".07",(True,False)),(".01",(False,False)),(".10",(True,True))]:
        ns,_=execute(3,10,{"return_rate":D(rate)},ns=ns)
        check(f"2.3 independent flags recalculated {rate}",(ns.get("reached_target"),ns.get("reached_high_return")),expected)
    ns,_=execute(4,25)
    ns,_=execute(4,26,ns=ns)
    exact_pl=F(22400)-F(20000)
    check("2.4.20 independent profit and return",(F(ns["profit_loss"]),F(ns["return_rate"])),(exact_pl,exact_pl/F(20000)))
    for a,expected in [("9999.99",False),("10000",True),("10000.01",True)]:
        vals(4,29,("is_material",),(expected,),{"amount":D(a)})
    # The exact-source finite guard distinguishes both kinds of NaN and infinity.
    for token in ("NaN","sNaN","Infinity","-Infinity","0"):
        vals(1,17,("is_valid_balance",),(token=="0",),override={"balance":D(token)})
    # Supplemental language semantics probes, not new source listings.
    for token in ("NaN","sNaN"):
        for op in ("==","!=","<",">="):
            for trap in (True,False):
                with localcontext() as c:
                    c.traps[InvalidOperation]=trap;c.clear_flags()
                    try: actual=eval("x "+op+" y",{"x":D(token),"y":D(0)})
                    except InvalidOperation: actual="InvalidOperation"
                    signal=(token=="sNaN" or op in ("<",">="))
                    expected="InvalidOperation" if signal and trap else op=="!="
                    check(f"supplemental {token} {op} trap={trap}",(actual,c.flags[InvalidOperation]),(expected,signal))
    check("2.2 NaN explanation distinguishes signaling NaN","signaling NaN" in docs[2],True)
    check("2.3 inline-suite grammar qualification","same line" in docs[3],True)
    check("2.3 exactly-one selection qualification","when condition evaluation completes normally" in docs[3],True)
    # Demonstrate why a no-display-rounding rule is not itself an exact arithmetic contract:
    a=D("1000");b=D("1000.010000000000000000000000000004")
    exact=abs(F(a)-F(b))
    check("supplemental exact difference exceeds tolerance",exact>F("0.010"),True)
    with localcontext() as c:
        c.prec=28;c.clear_flags()
        ns,_=execute(1,11,override={"system_a":a,"system_b":b})
        check("bounded precision counterexample (observed, not accepted for general reconciliation)",(ns["is_reconciled"],c.flags[Inexact]),(True,True))
    with localcontext() as c:
        c.prec=40
        ns,_=execute(1,11,override={"system_a":a,"system_b":b})
        check("same exact source with sufficient context",(F(ns["difference"]),ns["is_reconciled"]),(exact,False))
    for sec in (1,2,4):
        check(f"2.{sec} reconciliation precision assumption","sufficient working precision" in docs[sec],True)
    # Review existing answer code by headings, preserving historical fence indexes.
    for idx,key,expected in [(1,"target_reached",False),(3,"is_valid",True),(4,"passes_screen",True),(5,"valid_relationship",True),(6,"supported",True),(8,"classification","positive"),(9,"classification","Moderate liquidity")]:
        vals("answers",idx,(key,),(expected,))
    for r,g,expect in [(".09",".03",True),(".03",".03",False),(".02",".03",False)]:
        vals("answers",5,("valid_relationship",),(expect,),override={"discount_rate":D(r),"growth_rate":D(g)})
    # New companion examples appended after existing fences to preserve all historical ordinals.
    supplemental=re.search(r"^## Complete implementations for exercises 2\.13\.7 and 2\.13\.11–13\n(.*)",docs["answers"],re.M|re.S)
    check("companion requested executable implementations present",supplemental is not None,True)
    if supplemental:
        start=len(blocks(docs["answers"]))-len(blocks(supplemental[1]))+1
        assert len(blocks(supplemental[1]))==4
        for value,expect in [("999.99",False),("1000",True),("250000",True),("500000",True),("500000.01",False)]:
            vals("answers",start,("supported_logical","supported_chained"),(expect,expect),override={"loan_amount":D(value)})
        for value,expect in [("99999.99","Below target"),("100000","Exactly at target"),("102500","Above target")]:
            vals("answers",start+1,("classification",),(expect,),override={"balance":D(value)})
        for investment,ret,years,expect in [("50000",".07",5,True),("0",".07",5,False),("50000","0",5,False),("50000",".07",4,False)]:
            vals("answers",start+2,("passes_screen",),(expect,),override={"investment":D(investment),"expected_return":D(ret),"years":years})
        for value,expect in [("99999.99","Contribution required"),("100000","Target already funded"),("102500","Target already funded")]:
            vals("answers",start+3,("status",),(expect,),override={"balance":D(value)})
print(f"{sum(results)}/{len(results)} predicates passed; {len(results)-sum(results)} failed; {len(executions)} controlled listing executions")
sys.exit(not all(results))
