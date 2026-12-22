"""Exact sequential listings, independent rational expectations and exercise probes.

Usage: python check_returns_scope.py CHAPTER_DIR
All lab fences run in separate namespaces; one exercise modifies a lab signature
in memory only and another derives a print-only variant. Neither is source execution.
"""
import ast
import contextlib
from decimal import Decimal as D, localcontext, ROUND_HALF_EVEN, Overflow, Underflow, InvalidOperation
from fractions import Fraction as F
import hashlib
import io
from pathlib import Path
import platform
import re
import sys
import types

root = Path(sys.argv[1])
checks = []
runs = []
def check(label, actual, expected):
    passed = actual == expected
    checks.append(passed)
    print(f"{'PASS' if passed else 'FAIL'} {label}: {actual!r} expected {expected!r}")

def approx(label, actual, exact):
    good = (type(actual) is D and actual.is_finite() and
            abs(F(actual)-F(exact)) <= max(F(1), abs(F(exact)))*F(1,10**25))
    check(label, good, True)

def exception(fn, *args, **kwargs):
    try:
        x = fn(*args, **kwargs)
        return ("returned", str(x))
    except Exception as exc:
        return type(exc).__name__

def codeblocks(path):
    return re.findall(r"(?ms)^```python[^\n]*\n(.*?)^```[ \t]*$", path.read_text())

def run(label, code, scope):
    out = io.StringIO()
    error = None
    try:
        with contextlib.redirect_stdout(out):
            exec(compile(code, label, "exec"), scope)
    except Exception as exc:
        error = type(exc).__name__ + ": " + str(exc)
    runs.append(label)
    print("SOURCE", label, hashlib.sha256(code.encode()).hexdigest(),
          "stdout", repr(out.getvalue()), "error", repr(error))
    check(label + " execution", error, None)
    return out.getvalue()

def fv(p,r,n):
    return F(p)*(1+F(r))**n

def projection_probes(label, func):
    for p,r,n in [("1000",".05",2),("2000",".04",3),("17.2","-.125",4),
                  ("1000","0",1000),("0",".07",5),("13.4",".1",0)]:
        approx(f"{label} FV {p}/{r}/{n}", func(D(p),D(r),n), fv(p,r,n))
    for p,r,n,err in [
        ("1000",D(".05"),2,"TypeError"), (D(1000),.05,2,"TypeError"),
        (D(1000),D(".05"),True,"TypeError"), (D(1000),D(".05"),None,"TypeError"),
        (D(1000),D(".05"),-1,"ValueError"), (D(1000),D(".05"),1001,"ValueError"),
        (D(-1),D(".05"),0,"ValueError"),(D(1000),D(-1),0,"ValueError"),
        (D(1000),D("-1.1"),2,"ValueError")]:
        check(label+" reject "+repr((p,r,n)),exception(func,p,r,n),err)
    for trapped in (True,False):
        with localcontext() as c:
            c.traps[InvalidOperation]=trapped
            for val in ("NaN","sNaN","Infinity","-Infinity"):
                check(label+" principal "+val+str(trapped),exception(func,D(val),D(".05"),0),"ValueError")
                check(label+" rate "+val+str(trapped),exception(func,D(1000),D(val),0),"ValueError")
    # Under a very small exponent range, overflow is untrapped: require a
    # deliberate rejection rather than a nonfinancial special value.
    with localcontext() as c:
        c.prec=3; c.Emax=2; c.Emin=-2
        c.traps[Overflow]=False; c.traps[InvalidOperation]=False; c.traps[Underflow]=False
        check(label+" untrapped overflow",exception(func,D("900"),D("1"),2),"ValueError")
        check(label+" zeroed growth factor/power or balance",
              exception(func,D("100"),D("-.99999999"),2),"ValueError")
        check(label+" positive amount rounds to zero",
              exception(func,D(".0001"),D("-.9"),1),"ValueError")
        check(label+" legitimate zero principal",func(D(0),D("-.9"),1),D(0))
        check(label+" zero horizon unchanged",func(D("1.234567"),D(".1"),0),D("1.234567"))
    with localcontext() as c:
        c.prec=3; c.Emax=2; c.Emin=-2
        c.traps[Overflow]=True
        check(label+" trapped overflow",exception(func,D("900"),D("1"),2),"Overflow")

print("ENV",platform.python_version(),platform.platform())
with localcontext() as c:
    c.prec=28;c.rounding=ROUND_HALF_EVEN
    scopes={};labs={}
    expected_outputs={
        4:"Displayed amount: 1102.50\nComputed future value: 1102.50\nPASS: return-value checks\n",
        5:"No contribution: 1050.00\nEnd contribution: 1150.00\nBeginning contribution: 1155.00\nPASS: default and keyword argument checks\n",
        6:"3% scenario: 1060.90\n7% scenario: 1144.90\nOriginal principal: 1000.00\nPASS: variable scope and scenario isolation checks\n"}
    for n in (4,5,6):
        path=next(root.glob(f"3.{n:02}-*.md")); b=codeblocks(path)
        scope={};scopes[n]=scope
        for i,code in enumerate(b[:-1],1):
            out=run(f"3.{n}/{i}",code,scope)
            if n==4 and i in (1,3,4,10):
                check(f"3.4/{i} transcript",out,{1:"Future value: 1102.50\n",3:"250\n",4:"Net cash flow: 250.00\n",10:"First target period: 0\n"}[i])
        lab={};labs[n]=lab
        out=run(f"3.{n}/{len(b)} isolated lab",b[-1],lab)
        check(f"3.{n} lab transcript",out,expected_outputs[n])

    s,l=scopes[4],labs[4]
    # Section 3.4 exercises 1–7, excluding prose-only reasoning.
    code=codeblocks(next(root.glob("3.04-*.md")))[0]
    tree=ast.parse(code)
    definition=tree.body[1]
    assert isinstance(definition,ast.FunctionDef) and isinstance(definition.body[-1],ast.Return)
    definition.body[-1]=ast.Expr(ast.Call(ast.Name("print",ast.Load()),[definition.body[-1].value],[]))
    scope={"Decimal":D}
    exec(compile(ast.fix_missing_locations(ast.Module(body=[definition],type_ignores=[])),"supplemental-print-variant","exec"),scope)
    out=io.StringIO()
    with contextlib.redirect_stdout(out):
        result=scope["future_value"](D(1000),D(".05"),2)
    check("3.4 E1 supplemental return",result,None)
    check("3.4 E1 supplemental printed numeric",D(out.getvalue().strip()),D("1102.50"))
    for inflow,outflow in [(1200,950),(10,10),(8,12)]:
        check("3.4 E2 signed net",s["net_cash_flow"](D(inflow),D(outflow)),D(inflow-outflow))
    check("3.4 E3 numeric output type",type(s["future_value"](D(1000),D(".05"),2)),D)
    check("3.4 E3 formatting output type",type(s["display_amount"]),str)
    for balances,target,expected in [([100,110,121],121,2),([100],100,0),([100],101,None),([],100,None),([100,105,90,105],105,1)]:
        check("3.4 E4 target index",s["first_target_period"](list(map(D,balances)),D(target)),expected)
    projection_probes("3.4 lab",l["future_value"])
    a=[D(2)];returned=s["same_schedule"](a);returned.append(D(-1))
    check("3.4 E6 returned identity",returned is a,True)
    check("3.4 E6 alias mutation",a,[D(2),D(-1)])
    for start,end in [(100,120),(100,100),(100,80)]:
        check("Ch3 E4 signed gain",s["investment_gain"](D(start),D(end)),D(end-start))
        check("Ch3 E4 incomplete gain",s["positive_gain_only"](D(start),D(end)),D(end-start) if end>start else None)
    check("3.4 tuple output",s["investment_summary"](D(100),D(90)),(D(90),D(-10)))
    check("3.4 dictionary output",s["named_investment_summary"](D(100),D(90)),{"ending_amount":D(90),"gain":D(-10)})

    s,l=scopes[5],labs[5];p=D(1000);r=D(".05")
    for n in (None,1,0,3):
        args=() if n is None else (n,)
        approx("3.5 E1 horizon "+str(n),s["future_value_one_period"](p,r,*args),fv(p,r,1 if n is None else n))
    check("3.5 E2 reordered keywords",s["future_value"](periods=2,periodic_rate=r,present_value=p),D("1102.50"))
    check("3.5 E3 required keyword",exception(s["next_balance"],p,r),"TypeError")
    check("3.5 E3 timing positional rejected",exception(s["next_balance"],p,r,D(100),"end"),"TypeError")
    for v,expected in [((),1),((1,),1),((0,),0),((None,),None)]:
        check("Ch3 E5 selected_periods "+repr(v),s["selected_periods"](*v),expected)
    check("3.5 saved default",s["saved_default"](),2)
    check("3.5 positional-only",exception(s["signed_difference"],ending_amount=D(5),starting_amount=D(3)),"TypeError")
    adv=l["advance_balance"]
    for balance,rate,contrib in [(1000,".05",100),(1000,"0",100),(1000,"-.1",100),(0,".05",100),(0,".05",0)]:
        for timing in ("end","beginning"):
            b,rr,cc=D(balance),D(rate),D(contrib)
            expected=F(balance)*(1+F(rate))+F(contrib)*(1+F(rate) if timing=="beginning" else 1)
            approx("3.5 E5 timing "+str((balance,rate,contrib,timing)),adv(b,rr,contribution=cc,contribution_timing=timing),expected)
    # E4: remove default from exact lab function via AST. Keep all call
    # operations in the exercise probe explicit; canonical lab is unchanged.
    tree=ast.parse(codeblocks(next(root.glob("3.05-*.md")))[-1])
    function=tree.body[1];assert function.name=="advance_balance"
    idx=[a.arg for a in function.args.kwonlyargs].index("contribution_timing")
    function.args.kw_defaults[idx]=None
    scope={"Decimal":D}
    exec(compile(ast.fix_missing_locations(ast.Module(body=[function],type_ignores=[])),"supplemental-required-timing","exec"),scope)
    required=scope["advance_balance"]
    check("3.5 E4 omitted timing",exception(required,p,r),"TypeError")
    for b,rr,cc,t in [(p,r,D(0),"end"),(p,r,D(100),"end"),(p,r,D(100),"beginning"),(p,D(0),D(100),"end"),(p,D("-.1"),D(0),"end"),(D(0),r,D(0),"end")]:
        approx("3.5 E4 explicit timing "+str((b,rr,cc,t)),required(b,rr,contribution=cc,contribution_timing=t),
               F(b)*(1+F(rr))+F(cc)*(1+F(rr) if t=="beginning" else 1))
    for trapped in (True,False):
        with localcontext() as c:
            c.traps[InvalidOperation]=trapped
            for val in ("NaN","sNaN","Infinity","-Infinity"):
                for name in ("balance","periodic_rate","contribution"):
                    params=dict(balance=p,periodic_rate=r,contribution=D(0))
                    params[name]=D(val)
                    check("3.5 E6 "+name+val+str(trapped),exception(adv,**params),"ValueError")
    for rate in ("-1","-1.1"):
        check("3.5 E6 rate "+rate,exception(adv,p,D(rate)),"ValueError")
    with localcontext() as c:
        c.prec=3;c.Emax=2;c.Emin=-2;c.traps[Overflow]=False;c.traps[InvalidOperation]=False;c.traps[Underflow]=False
        for timing in ("end","beginning"):
            check("3.5 untrapped overflow "+timing,exception(adv,D(900),D(1),contribution_timing=timing),"ValueError")
            check("3.5 zero factor "+timing,exception(adv,D(100),D("-.99999999"),contribution_timing=timing),"ValueError")
            check("3.5 positive amount rounds to zero "+timing,exception(adv,D(".0001"),D("-.9"),contribution_timing=timing),"ValueError")
            check("3.5 legitimate zero balance "+timing,adv(D(0),D("-.9"),contribution_timing=timing),D(0))
    provided=[]
    check("3.5 E7 explicit empty list identity",s["append_cash_flow"](D(1),provided) is provided,True)
    empty=[];check("3.5 E7 replacement loses identity",(empty or []) is empty,False)
    check("3.5 E8 public rename",exception(s["future_value"],principal=p,periodic_rate=r,periods=1),"TypeError")
    check("3.5 shared default identity",s["shared_cash_flows"](D(300)) is s["shared_cash_flows"](D(400)),True)

    s,l=scopes[6],labs[6]
    check("3.6 E1 rebinding",s["replace_local_balance"](D(1000)),D(0))
    check("3.6 E1 module balance unchanged",s["balance"],D(1000))
    for rate in (D(".03"),D(".07"),D("-.1")):
        approx("3.6 E2 independent scenario",l["make_projector"](rate)(p,2),fv(p,rate,2))
    rates=[D(".03"),D(".07"),D("-.1")]
    forward=[l["project_balance"](p,x,2) for x in rates]
    backward=[l["project_balance"](p,x,2) for x in reversed(rates)]
    check("3.6 E2 reverse order",backward,list(reversed(forward)))
    check("3.6 E3 read global",s["balance_using_module_rate"](p),D(1100))
    check("3.6 E3 deliberate unbound",exception(s["broken_rate_adjustment"]),"UnboundLocalError")
    # E4 empty input is a supplemental conditional-binding demonstration.
    def last_flow(flows):
        for flow in flows: last=flow
        return last
    check("3.6 E4 empty local binding supplemental",exception(last_flow,[]),"UnboundLocalError")
    check("3.6 E4 existing conditional unbound",exception(s["incomplete_gain"],D(1),D(1)),"UnboundLocalError")
    one,two=s["make_running_total"](),s["make_running_total"]()
    for fn,amt,exp in [(one,100,100),(two,5,5),(one,-20,80),(two,3,8)]:
        check("3.6 E5 separate closure",fn(D(amt)),D(exp))
    check("3.6 E6 retained closure",s["make_growth_function"](D(".04"))(D(100)),D(104))
    check("3.6 E7 explicit rate",s["balance_with_explicit_rate"](p,D(".08")),D(1080))
    shared=[];check("3.6 E8 None return",s["append_observation"](shared,D(10)),None)
    check("3.6 E8 list mutation",shared,[D(10)])
    with localcontext() as c:
        c.prec=3; low=s["balance_with_explicit_rate"](D("1234.5"),D(".0345"))
        c.prec=28;high=s["balance_with_explicit_rate"](D("1234.5"),D(".0345"))
        check("3.6 E9 context changes output",low!=high,True)
        approx("3.6 E9 high precision",high,F("1234.5")*(1+F(".0345")))
    projection_probes("3.6 lab",l["project_balance"])
    check("Ch3 E7 unbound",exception(s["broken_rate_adjustment"]),"UnboundLocalError")
    check("Ch3 E7 explicit spread",s["adjusted_rate"](r,D(".01")),D(".06"))
    check("Ch3 E10 caller Decimal unchanged",s["balance"],D(1000))
    supplied=[];s["append_observation"](supplied,D(2))
    check("Ch3 E10 shared list",supplied,[D(2)])
    # Exact existing companion module; imports exact project source.
    project=types.ModuleType("financial_functions")
    sys.modules[project.__name__]=project
    run("3.14 project library",codeblocks(next(root.glob("3.14-*.md")))[0],project.__dict__)
    companion={"__name__":"chapter03_solutions"}
    run("3.15 companion module",codeblocks(next((root/"solutions").glob("3.15-*.md")))[0],companion)
    append=companion["append_flow"]
    a=append(D(1));b=append(D(-2));explicit=[]
    check("Ch3 E6 fresh",a is not b,True)
    check("Ch3 E6 contents",(a,b),([D(1)],[D(-2)]))
    check("Ch3 E6 explicit None",append(D(3),None),[D(3)])
    check("Ch3 E6 explicit list identity",append(D(4),explicit) is explicit,True)
    check("Ch3 E6 explicit list contents",explicit,[D(4)])
    check("Ch3 E6 signal NaN rejected",exception(append,D("sNaN")),"ValueError")
    check("Ch3 E6 wrong representation",exception(append,1),"TypeError")
    # E7 3.4 present-value output contract derives from project exact library.
    pv=project.present_value(D(144),periodic_rate=D(".2"),periods=2)
    check("3.4 E7 time-0 PV",pv,D(100))
    check("3.4 E7 invalid zero horizon",exception(project.present_value,D(144),periodic_rate=D("NaN"),periods=0),"ValueError")

print("TOTAL",sum(checks),"/",len(checks),"SOURCE_LISTINGS",len(runs))
sys.exit(not all(checks))
