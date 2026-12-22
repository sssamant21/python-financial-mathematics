"""Pinned Chapter 2.8–2.10 and answers 23–32 checks. Python standard library only.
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
docs={i:next(root.glob(f"2.{i:02}-*.md")).read_text() for i in (8,9,10)}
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
    fragment=(sec==10 and idx in (1,5))
    if fragment:
        tree=ast.parse("for _qa_item in (1,):\n"+"".join("    "+line for line in code.splitlines(keepends=True))+"    _qa_tail = True\n")
    else:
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
    if tree.body and isinstance(tree.body[-1],ast.Expr) and not isinstance(tree.body[-1].value,ast.Constant):
        tree.body[-1]=ast.Assign(targets=[ast.Name(id="_qa_expression",ctx=ast.Store())],value=tree.body[-1].value)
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
            try:
                exec(compile(ast.fix_missing_locations(tree),fname,"exec"),scope)
            except (TypeError,ValueError,InvalidOperation) as exc:
                scope["_qa_error"]=type(exc).__name__
                if (sec,idx)!=(8,37):raise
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
def output(sec,idx,expected,inputs=None,overrides=None):
    s,lines=execute(sec,idx,inputs,overrides)
    check(f"{sec}/{idx} stdout",lines,expected)
    check(f"{sec}/{idx} no exception",s.get("_qa_error"),None)
    return s
def expression(i,expected,inputs=None):
    s,_=execute(8,i,inputs)
    check(f"8/{i} expression",list(s.get("_qa_expression",[])) if isinstance(s.get("_qa_expression"),(range,list)) else s.get("_qa_expression"),expected)
def labels(lo,hi): return list(map(str,range(lo,hi+1)))
def amounts(lines,p,r,first=1):
    for n,row in enumerate(lines,first):
        period,value=row.split()
        check("period "+str(n),int(period),n)
        approx("amount "+str(n),D(value),F(p)*(1+F(r))**n)
def cross(p,r,t,h): return next((i for i in range(h+1) if F(p)*(1+F(r))**i>=F(t)),None)
print("ENV",platform.python_version(),platform.platform())
with localcontext() as ctx:
    ctx.prec=28
    for i,a,z in [(1,1,5),(7,0,3),(8,1,3),(12,1,12),(13,1,36),(15,1,8),(16,1,24),(28,1,4),(34,1,5)]:output(8,i,labels(a,z))
    for i,e in [(3,[0,1,2,3,4]),(4,[0,1,2,3,4]),(5,[1,2,3,4,5]),(6,[1,2,3,4,5]),(18,[0,3,6,9,12]),(19,[0,3,6,9,12]),(29,[1,2,3,4,5]),(30,[1,2,3,4,5]),(33,list(range(1,13))),(36,[1,2,3,4,5]),(38,list(range(1,12))),(39,list(range(13)))]:expression(i,e)
    expression(2,[1,3,5],{"start":1,"stop":6,"step":2})
    expression(17,[5,3,1],{"start":5,"stop":0,"step":-2})
    expression(14,[1,2,3],{"number_of_periods":3})
    expression(31,[0,1,2],{"cash_flows":[1,2,3]})
    expression(32,[1,2,3],{"cash_flows":[1,2,3]})
    output(8,9,[f"Year {n}" for n in range(1,6)])
    for i,p,r,first in [(10,10000,".05",1),(11,5000,".04",0)]:
        s,o=execute(8,i);check(f"8/{i} length",len(o),6-first);amounts(o,p,r,first)
    output(8,20,[f"Checkpoint at month {n}" for n in (0,3,6,9,12)])
    output(8,21,["5","4","3","2","1"])
    output(8,22,[f"Payment {n}" for n in range(1,13)])
    s,o=execute(8,23)
    check("12 zero-interest payments",[(int(a),D(b)) for a,b in map(str.split,o)],[(i,D(12000-1000*i)) for i in range(1,13)])
    s,_=execute(8,24)
    approx("period 1–3 PV",s["present_value"],sum(F(cf)/F(21,20)**i for i,cf in enumerate((200,300,500),1)))
    for i in (25,26,40,41,42):
        s,_=execute(8,i,{"cash_flows":[10,20,30]});check(f"8/{i} last value",s.get("cash_flow"),30)
    vals(8,27,{"period":3},{"number_of_periods":3})
    output(8,35,["[1, 2, 3, 4, 5]"])
    for n,err in [(12,None),(1,None),(0,"ValueError"),(-1,"ValueError"),(True,"ValueError"),(2.5,"ValueError"),("3","ValueError"),(101,"ValueError")]:
        s,o=execute(8,37,overrides={"number_of_periods":n})
        check(f"8/37 period domain {n!r}",s.get("_qa_error"),err)
        if err is None:check("period count",len(o),n)
    s,o=execute(8,43)
    check("period 0 through 5 display",o,[f"Period {i}: {(D(closed(10000,'.05',0,i).numerator)/D(closed(10000,'.05',0,i).denominator)):.2f}" for i in range(6)])
    s,o=execute(8,44);check("monthly contributions",[(int(a),D(b)) for a,b in map(str.split,o)],[(i,D(500*i)) for i in range(1,13)])
    s,o=execute(8,45)
    for i,row in enumerate(o,1):approx(f"discount {i}",D(row.split()[1]),F(50,53)**i)
    pairs=[f"{y} {m}" for y in range(1,4) for m in range(1,5)]
    output(9,1,pairs)
    vals(9,2,{},{"condition_a":True,"condition_b":True})
    vals(9,3,{"item_a":2,"item_b":4},{"sequence_a":[1,2],"sequence_b":[3,4]})
    output(9,4,["Investment passes initial screening."])
    for i in (5,21):
        for rate,risk in [(0.08,4),(.079,4),(.08,5)]:output(9,i,["Approved"] if rate>=.08 and risk<=4 else [],{"expected_return":rate,"required_return":.08,"risk_score":risk,"maximum_risk":4})
    for rate,risk,want in [(.08,4,"Approve"),(.07,6,"Reject: return too low"),(.08,5,"Reject: risk too high")]:
        output(9,6,[want],overrides={"expected_return":rate,"risk_score":risk})
    output(9,7,[f"Year {y}, Quarter {m}" for y in range(1,4) for m in range(1,5)])
    output(9,8,[f"Year {y}, Month {m}" for y in range(1,4) for m in range(1,13)])
    output(9,9,[f"Year {y}, Month {m}: ${D(100000)*D('1.05')**(y-1):,.2f}" for y in range(1,4) for m in range(1,13)])
    output(9,10,[f"{(i-1)//12+1} {(i-1)%12+1} {i}" for i in range(1,37)])
    output(9,11,[f"Growth: {g}%, Discount: {r}%" for g in ("3.0","5.0","7.0") for r in ("6.0","8.0","10.0")])
    for i,gs,rs in [(0,dec(".02",".03",".04"),dec(".07",".08",".09")),(1,dec(".08",".09"),dec(".08",".10"))]:
        s,o=execute(9,12,overrides={"growth_rates":gs,"discount_rates":rs})
        eligible=[(g,r) for g in gs for r in rs if r>g]
        check("stable grid count",len(o),len(eligible))
        for line,(g,r) in zip(o,eligible):
            exact=F(100000)*(1+F(g))/(F(r)-F(g))
            check("terminal value display",line,f"g={g:.1%}, r={r:.1%}, TV=${D(exact.numerator)/D(exact.denominator):,.2f}")
    output(9,13,["Outflow: -1000.00","Inflow: 300.00","Outflow: -200.00","Inflow: 700.00"])
    output(9,13,["Outflow: -1","Zero cash flow: 0","Inflow: 1"],overrides={"cash_flows":dec(-1,0,1)})
    output(9,14,["1000","1200","1400"])
    output(9,14,[],overrides={"investment_active":False})
    output(9,15,["Standard inflow","Large outflow","Large inflow","Standard outflow"])
    output(9,15,["Zero cash flow","Large inflow","Large outflow"],overrides={"transactions":dec(0,10000,-1000)})
    from types import SimpleNamespace
    vals(9,16,{"portfolio_total":14,"security_total":9},{"portfolios":[[SimpleNamespace(value=2),SimpleNamespace(value=3)],[SimpleNamespace(value=9)]]})
    output(9,17,["Annual total: 330","Annual total: 420","Grand total: 750"])
    for i in (18,23):
        for rates in (dec(".04",".07",".10"),dec(".10",".04",".07")):
            s,o=execute(9,i,overrides={"return_scenarios":rates})
            check(f"9/{i} scenario length",len(o),15)
            for j,line in enumerate(o):
                rate=rates[j//5];year=j%5+1;f=closed(50000,str(rate),0,year);v=D(f.numerator)/D(f.denominator)
                expect=(f"Year {year}: ${v:,.2f}" if i==18 else f"Return {rate:.1%}, Year {year}, Balance ${v:,.2f}")
                check("independent scenario path",line,expect)
    output(9,19,["1000","1200","1300","1500","1600","1700"])
    vals(9,20,{"scenario":9,"year":19,"month":11})
    output(9,22,[f"Year {(i-1)//12+1}, Month {(i-1)%12+1}, Cash = ${100000+6000*i:,.2f}" for i in range(1,37)])
    for c,d,want in [(679,.4,"Not eligible — credit score below example threshold"),(680,.4001,"Not eligible — DTI above example threshold"),(680,.4,"Eligible — Tier 3"),(720,.4,"Eligible — Tier 2"),(760,.4,"Eligible — Tier 1")]:
        output(9,24,[want],overrides={"credit_score":c,"debt_to_income":d})
    ns={"Decimal":D}
    for flags,expected in [((True,True,True),"Approve"),((True,True,False),"Reject"),((False,True,True),"Reject")]:
        vals(9,25,{"decision":expected},dict(zip(("meets_return_requirement","meets_risk_requirement","has_sufficient_liquidity"),flags)),ns=ns)
    vals(10,1,{"_qa_tail":"<unassigned>"})
    s,o=execute(10,2);check("five annual growth displays",o,[f"Year {n}: ${D(closed(10000,'.06',0,n).numerator)/D(closed(10000,'.06',0,n).denominator):,.2f}" for n in range(1,6)])
    output(10,3,labels(1,9))
    vals(10,5,{"_qa_tail":"<unassigned>"},{"balance":10,"target_balance":10})
    vals(10,5,{"_qa_tail":True},{"balance":9,"target_balance":10})
    for idx,p,r,t,h in [(4,50000,".08",100000,50),(23,50000,".07",100000,30)]:
        for start,target,horizon in [(p,t,h),(t,t,0),(t,t,5),(p,t,0),(p,t,cross(p,r,t,h)),(p,t,cross(p,r,t,h)-1)]:
            overrides={"target_balance":D(target),"maximum_years":horizon,("balance" if idx==4 else "initial_investment"):D(start)}
            s,o=execute(10,idx,overrides=overrides)
            expected=cross(start,r,target,horizon)
            check(f"10/{idx} crossing",s.get("target_year"),expected)
            end=horizon if expected is None else expected
            approx("ending balance",s["balance"],closed(start,r,0,end))
            if idx==4:
                want=["Target not reached within model horizon."] if expected is None else [f"Target reached in Year {expected}: ${s['balance']:,.2f}"]
            else:
                want=[f"Target not reached within {horizon} years."] if expected is None else [f"Target reached in Year {expected}.",f"Balance: ${s['balance']:,.2f}"]
            check("explicit result",o,want)
    s,o=execute(10,6)
    # Fixed-rate, end-payment recurrence independently via exact annuity closed form.
    n=next(i for i in range(1,25) if closed(10000,".01",-900,i)<=0)
    check("loan first paid",s["month"],n);check("loan balance",s["loan_balance"],D(0))
    prev=closed(10000,".01",-900,n-1);approx("capped final payment",s["payment"],prev*F(101,100))
    s,o=execute(10,6,overrides={"loan_balance":D(0)})
    check("already paid no extra month",s.get("month"),0)
    check("already paid report",o,["Loan repaid in Month 0"])
    s,o=execute(10,6,overrides={"maximum_months":1})
    check("outstanding horizon report",bool(o) and "not repaid" in o[-1].lower(),True)
    s,o=execute(10,7);check("unbounded fixed fixture only",s["year"],cross(50000,".08",100000,50))
    s,o=execute(10,8);check("bounded zero-return horizon",(s["year"],s["balance"]),(100,D(50000)))
    s,o=execute(10,8,overrides={"balance":D(100000),"maximum_years":0})
    check("while period zero explicit report",o,["Target reached in Year 0."])
    output(10,9,["1","2","4","5"])
    output(10,10,["Observed return: 2.00%","Observed return: -1.00%","Observed return: 3.00%","Observed return: 1.00%"])
    vals(10,11,{"skipped_observations":2},{"financial_data":[0,None,1,None]})
    vals(10,12,{"missing_count":2,"zero_count":1,"processed_count":2},{"transactions":[None,0,2,None,-1]})
    output(10,13,[f"Evaluate: g={g:.1%}, r={r:.1%}" for g,r in [(D(g),D(r)) for g in (".02",".04",".08") for r in (".06",".08",".10") if D(r)>D(g)]])
    vals(10,14,{"transaction":2},{"transactions":[None,0,2]})
    processed=[]
    vals(10,15,{"value":4},{"values":[1,2,3,4,5],"stop_condition":lambda v:v==4,"skip_condition":lambda v:v==2,"process":processed.append})
    check("stop/skip order",processed,[1,3])
    output(10,16,[f"{s} {y}" for s in range(1,4) for y in (1,2)])
    output(10,17,[f"{s} {y}" for s in range(1,4) for y in (1,2,4,5)])
    vals(10,18,{"target_found":True,"scenario":2,"period":2},{"scenarios":[1,2,3],"periods":iter([1,2,3]),"some_condition":False,"meets_target":lambda s,p:s==2 and p==2})
    for xs,expected in [(dec(99,100,101),["Target reached in Period 2"]),(dec(99),["Target was not reached within the projection."]),([],["Target was not reached within the projection."])]:
        output(10,19,expected,overrides={"projected_balances":xs,"target_balance":D(100)})
    output(10,20,["Target not found"],{"projected_balances":[99],"target_balance":100})
    output(10,20,[],{"projected_balances":[100],"target_balance":100})
    output(10,21,["Maximum attempts completed without success."])
    for p,r,h,expected in [(100000,".08",0,"Target reached."),(10000,".08",0,"At or below minimum balance."),(50000,"-.9",1,"At or below minimum balance."),(50000,".0",1,"Model horizon reached without another terminal state.")]:
        output(10,22,[expected],overrides={"balance":D(p),"annual_return":D(r),"maximum_years":h})
    vals(10,24,{"evaluated":8,"skipped":1,"total_combinations":9})
    output(10,25,["Minimum cash breached in Period 4: $48,000.00"])
    output(10,25,["Minimum cash was not breached."],overrides={"cash_balances":dec(50000,51000)})
    expected29=closed(20000,".06",0,16)
    check("29 independent first-crossing bracket",closed(20000,".06",0,15)<50000<=expected29,True)
    approx("29 published internal claim",D(re.search(r"Internal balance: `([0-9.]+)`",answer(29))[1]),expected29)
    check("primary runnable answers present","## Complete implementations for exercises 2.13.23–32" in docs["answers"],True)
    check("31 representation prerequisite","representation" in answer(31),True)
    check("target horizon/failure explanation","period 0" in answer(29) and "failure" in answer(29),True)
    if "## Complete implementations for exercises 2.13.23–32" in docs["answers"]:
        assert len(blocks(docs["answers"]))>=34
        output("answers",25,labels(1,15))
        output("answers",26,["Period 0"]+[f"Period {i}" for i in range(1,11)])
        output("answers",27,labels(1,20))
        for idx in (28,30):
            for rates in (dec(".03",".05",".07"),dec(".07",".03")):
                s,o=execute("answers",idx,overrides={"return_scenarios":rates})
                check("scenario count",len(o),5*len(rates))
                for j,row in enumerate(o):
                    rate,year,value=row.split();expected_rate=rates[j//5];expected_year=j%5+1
                    check("scenario and year",(D(rate),int(year)),(expected_rate,expected_year))
                    approx("scenario balance",D(value),closed(10000,str(expected_rate),0,expected_year))
        output("answers",29,[f"{(i-1)//4+1} {(i-1)%4+1} {i}" for i in range(1,13)])
        for idx,h in [(31,30),(34,25)]:
            for p,r,t,limit in [(20000,".06",50000,h),(20000,".06",50000,16),(20000,".06",50000,15),(50000,".06",50000,0),(20000,"0",50000,0),(20000,"0",50000,5)]:
                s,o=execute("answers",idx,overrides={"balance":D(p),"annual_return":D(r),"target":D(t),"maximum_years":limit})
                year=cross(p,r,t,limit)
                check("answer first year",s.get("target_year"),year)
                check("answer report",o,[f"Target reached in Year {year}." if year is not None else "Target not reached within model horizon."])
                approx("answer ending balance",s["balance"],closed(p,r,0,limit if year is None else year))
        vals("answers",32,{"processed":3,"missing":2,"total":D(6000)})
        vals("answers",32,{"processed":1,"missing":1,"total":D(0)},overrides={"cash_flows":[None,D(0)]})
        vals("answers",33,{"evaluated":2,"rejected":2})
        vals("answers",33,{"evaluated":2,"rejected":8},overrides={"scenarios":[D(".05"),D("NaN"),D("sNaN"),D("-1"),D("-1.1"),D("Infinity"),D(0),None,True,"0.05"]})
print(f"{sum(results)}/{len(results)} predicates passed; {len(results)-sum(results)} failed; {len(executions)} controlled listing executions; {len(set(executions))} distinct listings")
raise SystemExit(not all(results))
