"""Pinned Chapter 2.5–2.7 and answer 14–22 checks. Python standard library only.
Usage: python check_iteration.py chapter-02
Listing fixtures are explicit; unbounded templates are only run with bounded conditions.
"""
import ast
import contextlib
from decimal import Decimal as D, localcontext, Inexact, InvalidOperation
from fractions import Fraction as F
from math import prod
import hashlib
import io
from pathlib import Path
import platform
import re
import sys

root=Path(sys.argv[1])
docs={i:next(root.glob(f"2.{i:02}-*.md")).read_text() for i in (5,6,7)}
docs["answers"]=(root/"solutions/2.13-solutions-and-reference-implementations.md").read_text()
def blocks(s): return re.findall(r"^\x60{3}python\n(.*?)^\x60{3}[ \t]*$",s,re.M|re.S)
results=[]
executions=[]
def check(label,actual,expected):
    ok=actual==expected
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {label}: actual={actual!r} expected={expected!r}")
def approx(label,actual,expected):
    error=abs(F(actual)-expected)
    bound=max(F(1),abs(expected))*F(1,10**26)
    check(f"{label}: error={error} bound={bound}",error<=bound,True)
def execute(sec,idx,inputs=None,overrides=None,ns=None):
    code=blocks(docs[sec])[idx-1]
    scope={"Decimal":D} if ns is None else ns
    scope.update(inputs or {})
    tree=ast.parse(code)
    if overrides:
        replaced=set()
        for node in tree.body:
            if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
                name=node.targets[0].id
                if name in overrides:
                    value=overrides[name]
                    def expr(v):
                        if isinstance(v,D): return "Decimal("+repr(str(v))+")"
                        if isinstance(v,list): return "["+",".join(expr(i) for i in v)+"]"
                        return repr(v)
                    node.value=ast.parse(expr(value),mode="eval").body
                    replaced.add(name)
        assert replaced==set(overrides),(sec,idx,replaced,overrides)
    out=io.StringIO()
    count=0
    fname=f"listing:{sec}/{idx}"
    def trace(frame,event,arg):
        nonlocal count
        if event=="line" and frame.f_code.co_filename==fname:
            count+=1
            if count>10000:raise RuntimeError("QA bounded execution guard")
        return trace
    prior=sys.gettrace()
    try:
        with contextlib.redirect_stdout(out):
            sys.settrace(trace)
            exec(compile(ast.fix_missing_locations(tree),fname,"exec"),scope)
    finally:
        sys.settrace(prior)
    executions.append((sec,idx))
    print(f"SOURCE {sec}/{idx} sha256={hashlib.sha256(code.encode()).hexdigest()} prerequisites={inputs!r} overrides={overrides!r} stdout={out.getvalue()!r}")
    return scope,out.getvalue().splitlines()
def vals(sec,i,expected,inputs=None,overrides=None,ns=None,output=None):
    scope,lines=execute(sec,i,inputs,overrides,ns)
    check(f"{sec}/{i} values",tuple(scope.get(k,"<unassigned>") for k in expected),tuple(expected.values()))
    if output is not None:check(f"{sec}/{i} stdout",lines,output)
    return scope
def dec(*s):return [D(x) for x in s]
def closed(p,r,c,n,begin=False):
    p,r,c=map(F,(p,r,c))
    g=1+r
    return p*g**n+(c*n if r==0 else c*(g**n-1)/r*(g if begin else 1))
def answer(n):
    p=re.search(r"(?m)^### 2\.13\."+str(n)+r" — .*\n",docs["answers"])
    return re.split(r"(?m)^#{2,3} ",docs["answers"][p.end():],maxsplit=1)[0]
print("ENV",platform.python_version(),platform.platform())
with localcontext() as ctx:
    ctx.prec=28
    flows=dec("100.00","150.00","200.00")
    transactions=dec("1000.00","2500.00","4000.00")
    fee=D(".015")
    vals(5,1,{"item":3},{"iterable":[2,3],"statement":None})
    vals(5,2,{"cash_flows":flows})
    vals(5,3,{"cash_flow":flows[-1]},output=list(map(str,flows)))
    vals(5,4,{"cash_flow":flows[-1]},{"cash_flows":iter(flows)},output=list(map(str,flows)))
    vals(5,5,{"cash_flow":flows[-1]},{"cash_flows":flows},output=["Cash flow:","100.00","Cash flow:","150.00","Cash flow:","200.00","Processing complete."])
    vals(5,6,{"transaction_amounts":transactions,"fee_rate":fee})
    vals(5,7,{"raw_fee":D(60)},{"transaction_amounts":transactions,"fee_rate":fee},output=["15.00000","37.50000","60.00000"])
    vals(5,8,{"return_rate":D(".12")},output=["Below target","Target achieved","Target achieved"])
    vals(5,9,{"return_rate":D(".05")},{"returns":dec(".049",".05"),"target_return":D(".05")})
    vals(5,10,{"total_cash_flow":D(450)})
    for xs in ([],dec(1),dec(-3,0,4)):
        vals(5,10,{"total_cash_flow":sum(xs,D(0))},overrides={"cash_flows":xs})
    vals(5,11,{"meeting_target_count":2})
    vals(5,11,{"meeting_target_count":2},overrides={"returns":dec(".049",".05",".051")})
    vals(5,12,{"positive_total":D(1150),"negative_total":D(-1000)})
    vals(5,12,{"positive_total":D(8),"negative_total":D(-3)},overrides={"cash_flows":dec(-3,0,8)})
    vals(5,13,{"calculated_fees":dec(15,"37.5",60),"transaction_amounts":transactions},{"transaction_amounts":transactions[:],"fee_rate":fee})
    vals(5,14,{"total_cash_flow":D(0),"cash_flow":"<unassigned>"})
    vals(5,14,{"total_cash_flow":D(0),"cash_flow":"previous"},{"cash_flow":"previous"})
    vals(5,15,{"amount":D(60),"transaction_amounts":transactions},{"transaction_amounts":transactions[:],"fee_rate":fee})
    vals(5,16,{"fee_rate":fee,"raw_fee":D(60)},{"transaction_amounts":transactions})
    vals(5,17,{"raw_fee":D("37.5")})
    vals(5,18,{"classification":"Exceptional"},output=["0.03 Below Target","0.05 Target","0.08 Target","0.12 High","0.16 Exceptional"])
    vals(5,18,{"classification":"Exceptional"},overrides={"returns":dec(".049",".05",".099",".10",".149",".15")},output=["0.049 Below Target","0.05 Target","0.099 Target","0.10 High","0.149 High","0.15 Exceptional"])
    check("5 target rebinding explanation","unless the suite reassigns" in docs[5],True)
    vals(6,1,{},{"condition":False},output=[])
    vals(6,2,{},{"balance":D(10),"target_balance":D(10)},output=[])
    vals(6,3,{"balance":D(12000)},output=[])
    vals(6,4,{"balance":D(8000),"target_balance":D(10000),"contribution":D(500),"periods":0})
    vals(6,5,{"balance":D(10000)})
    for p,t,c,n in [(10000,10000,500,0),(9900,10000,500,1),(8000,10000,500,4)]:
        vals(6,6,{"balance":D(p+c*n),"periods":n},overrides={"balance":D(p),"target_balance":D(t),"contribution":D(c)})
    vals(6,7,{"balance":D("12155.0625"),"periods":4})
    check("6 growth crossing independently",F(10000)*F(21,20)**3<F(12000)<=F(10000)*F(21,20)**4,True)
    vals(6,8,{"balance":D(10400)})
    vals(6,9,{"balance":D(0),"payments":5,"payment":D(100)})
    vals(6,9,{"balance":D(0),"payments":1,"payment":D(600)},overrides={"balance":D(600)})
    vals(6,9,{"balance":D(0),"payments":0,"payment":"<unassigned>"},overrides={"balance":D(0)})
    vals(6,10,{"difference":D(".01")},{"difference":D(".02"),"tolerance":D(".01"),"refinement_step":D(".01")})
    vals(6,10,{"difference":D(".01")},{"difference":D(".01"),"tolerance":D(".01"),"refinement_step":D(".001")})
    common={"balance":D(8),"target_balance":D(10),"contribution":D(1)}
    vals(6,11,{"balance":D(10)},common,output=["8","9"])
    vals(6,12,{"balance":D(10)},common,output=["9","10"])
    vals(6,13,{"balance":D(10),"periods":2},dict(common,periods=0))
    vals(6,14,{},{"balance":D(10),"target_balance":D(10)})
    vals(6,15,{"iterations":1000},{"condition":True})
    vals(6,15,{"iterations":0},{"condition":False})
    for b,outcome in [(9,"Target not reached"),(10,"Target reached"),(11,"Target reached")]:
        vals(6,16,{"outcome":outcome},{"balance":D(b),"target_balance":D(10)})
    # Supplemental single-operation probe, never run a potentially nonterminating loop.
    with localcontext() as small:
        small.prec=3
        small.clear_flags()
        b=D(1000); gap=F(1001)-F(b)
        updated=b+D(1)
        check("supplemental context stagnation", (updated==b,small.flags[Inexact],gap),(True,True,F(1)))
    check("6 context-stagnation explanation", "can round an update back" in docs[6],True)
    vals(7,1,{"item":2},{"iterable":[1,2]})
    vals(7,2,{},{"condition":False})
    cf=dec("-1000.00","250.00","300.00","600.00")
    vals(7,3,{"cash_flows":cf})
    vals(7,4,{"cash_flow":cf[-1]},{"cash_flows":cf},output=list(map(str,cf)))
    vals(7,5,{"total_cash_flow":D(150)},{"cash_flows":iter(cf)})
    vals(7,6,{"running_balances":dec(-1000,-750,-450,150)},{"cash_flows":cf})
    vals(7,7,{"positive_total":D(1150),"negative_total":D(-1000),"zero_count":0},{"cash_flows":cf})
    vals(7,7,{"positive_total":D(8),"negative_total":D(-5),"zero_count":1},{"cash_flows":dec(-5,0,8)})
    # Deliberate limitation: else misclassifies NaN as zero if the ordering signal is untrapped.
    with localcontext() as specials:
        specials.traps[InvalidOperation]=False
        specials.clear_flags()
        vals(7,7,{"zero_count":1},{"cash_flows":dec("NaN")})
        check("documented invalid-input observation", specials.flags[InvalidOperation],True)
    check("7 explicit finite-input prerequisite", "finite, compatible" in docs[7],True)
    pairs=list(enumerate(cf))
    vals(7,8,{"cash_flows":pairs})
    vals(7,9,{"total_cash_flow":D(150)},{"cash_flows":pairs},output=["0 -1000.00 -1000.00","1 250.00 -750.00","2 300.00 -450.00","3 600.00 150.00"])
    vals(7,10,{"balance":D(7750)})
    rates=dec(".03",".04","-.02",".05")
    factor=prod(1+F(r) for r in rates)
    s=vals(7,11,{"balance":D("11022.648")})
    check("7 exact multiplicative factor",F(s["balance"]),10000*factor)
    check("7 actual manuscript arithmetic sum",F(re.search(r"sum of the supplied periodic returns is `([0-9.]+)%`",docs[7])[1])/100,sum(map(F,rates)))
    check("7 actual manuscript compound equation",F(re.search(r"B_4=.*?=([0-9.]+)",docs[7])[1]),10000*factor)
    check("7 actual manuscript compound narrative",F(re.search(r"Sequential compounding gives `([0-9.]+)`",docs[7])[1]),10000*factor)
    check("7 actual manuscript cumulative return",F(re.search(r"\(1\.05\)-1=([0-9.]+)",docs[7])[1]),factor-1)
    check("7 actual manuscript percent",F(re.search(r"or `([0-9.]+)%`",docs[7])[1])/100,factor-1)
    check("7 actual manuscript difference",F(re.search(r"ending-value difference in this example is `([0-9.]+)`",docs[7])[1]),10000*(factor-1-sum(map(F,rates))))
    vals(7,11,{"balance":D("11022.648")},overrides={"periodic_rates":list(reversed(rates))})
    vals(7,11,{"balance":D(10000)},overrides={"periodic_rates":[]})
    s=vals(7,12,{"balance":D(1450)})
    vals(7,13,{"balance":D(1450),"beginning_balance":D(1150),"ending_balance":D(1450)},ns=s)
    rows=[(D(1000),D(200),D(1200)),(D(1200),D(-50),D(1150)),(D(1150),D(300),D(1450))]
    s=vals(7,14,{"trace":rows,"balance":D(1450)})
    vals(7,15,{"differences":dec(0,0,0)},ns=s)
    vals(7,15,{"differences":dec(0,1,0)},inputs={"trace":[rows[0],(D(1200),D(-50),D(1151)),rows[2]],"beginning_balance":D(1150),"cash_flow":D(300),"ending_balance":D(1450)})
    vals(7,16,{"total_cash_flow":D(0)})
    check("7 reconciliation context qualification","sufficient working precision" in docs[7],True)
    # Published numeric claims and original two companion fragments.
    vals("answers",10,{"balance":D("16288.9462677744140625")},{"balance":D(10000),"annual_return":D(".05")})
    vals("answers",11,{"balance":D(12500)},{"balance":D(10000),"annual_return":D(".05"),"annual_contribution":D(2000)})
    expected18=closed(25000,".05",0,23)
    check("18 crossing exact bound",closed(25000,".05",0,22)<75000<=expected18,True)
    approx("18 published internal",D(re.search(r"Internal balance: `([0-9.]+)`",answer(18))[1]),expected18)
    vals_pv=[F(cf)/F(27,25)**i for i,cf in enumerate([5000,6000,7000],1)]
    for i,pv in enumerate(vals_pv,1):
        approx(f"22 published period {i}",D(re.search(rf"Period {i} PV: `([0-9.]+)`",answer(22))[1]),pv)
    approx("22 published total",D(re.search(r"Total: `([0-9.]+)`",answer(22))[1]),sum(vals_pv))
    check("19 reachability discussion","zero balance" in answer(19) and "negative balance" in answer(19) and "stagnation" in answer(19),True)
    check("21 count units clarified","observation count" in answer(21),True)
    check("22 rate-period explanation","effective annual rate" in answer(22) and "annual periods" in answer(22),True)
    check("answer runnable supplement present","## Complete implementations for exercises 2.13.14–18 and 2.13.20–22" in docs["answers"],True)
    if "## Complete implementations for exercises 2.13.14–18 and 2.13.20–22" in docs["answers"]:
        assert len(blocks(docs["answers"]))>=24
        # Newly appended complete companion listings; preserve older fence ordinals.
        vals("answers",17,{"balance":D(22500)},output=["1 12500","2 15000","3 17500","4 20000","5 22500"])
        s,out=execute("answers",18)
        check("15 prints all years", [int(line.split()[0]) for line in out],list(range(1,11)))
        for i,line in enumerate(out,1):approx(f"15 year {i}",D(line.split()[1]),closed(10000,".05",0,i))
        s,out=execute("answers",19)
        check("16 prints all five modeled years",[int(line.split()[0]) for line in out],list(range(1,6)))
        for i,line in enumerate(out,1):
            _,end,start=line.split()
            approx(f"16 end year {i}",D(end),closed(10000,".05",2000,i))
            approx(f"16 beginning year {i}",D(start),closed(10000,".05",2000,i,True))
        check("16 terminal displayed amounts",(f'{s["end_balance"]:,.2f}',f'{s["begin_balance"]:,.2f}'),("23,814.08","24,366.64"))
        for key,begin in [("end_balance",False),("begin_balance",True)]:
            approx("16 "+key,s[key],closed(10000,".05",2000,5,begin))
        for index,p,r,c,t,h in [(20,20000,0,5000,50000,20),(21,25000,".05",0,75000,30)]:
            expected=next(i for i in range(h+1) if closed(p,r,c,i)>=t)
            for horizon,target,principal in [(h,t,p),(expected,t,p),(expected-1,t,p),(0,p,p),(0,t,p),(h,t,t)]:
                oracle=next((i for i in range(horizon+1) if closed(principal,r,c,i)>=target),None)
                s,out=execute("answers",index,overrides={"balance":D(principal),"target":D(target),"maximum_years":horizon})
                check(f"crossing {index} {horizon}/{target}/{principal}",(s["first_year"],s["years"]),(oracle,horizon if oracle is None else oracle))
                approx("crossing balance",s["balance"],closed(principal,r,c,s["years"]))
                check("crossing printed outcome",out[-1],"Target not reached" if oracle is None else f"First target year: {oracle}")
        vals("answers",22,{"total":D(500)},output=["500"])
        vals("answers",23,{"positive":3,"negative":1,"zero":0,"total":4})
        vals("answers",23,{"positive":1,"negative":1,"zero":1,"total":3},overrides={"cash_flows":dec(-1,0,1)})
        s,out=execute("answers",24)
        for i,pv in enumerate(vals_pv):approx(f"22 source period {i+1}",s["present_values"][i],pv)
        approx("22 source total",s["total_pv"],sum(vals_pv))
        check("22 reported rounded total",out[-1],"Total PV: 15330.49")
print(f"{sum(results)}/{len(results)} predicates passed; {len(results)-sum(results)} failed; {len(executions)} controlled listing executions; {len(set(executions))} distinct listings")
raise SystemExit(not all(results))
