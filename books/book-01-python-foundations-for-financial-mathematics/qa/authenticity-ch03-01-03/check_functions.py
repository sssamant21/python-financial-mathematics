"""Execute Chapter 3.1–3.3 exact teaching listings and selected project/answer probes.
Usage: python check_functions.py chapter-03
Bare expression results are captured by AST assignment; intentionally failing call
is run in a fresh namespace. Inputs supplied only for stated context examples.
"""
import ast
import contextlib
from decimal import Decimal as D, localcontext, InvalidOperation, Inexact, Rounded, ROUND_HALF_EVEN
from fractions import Fraction as F
from pathlib import Path
import hashlib
import io
import platform
import re
import sys
import types

root=Path(sys.argv[1])
docs={i:next(root.glob(f"3.{i:02}-*.md")).read_text() for i in (1,2,3,14)}
def blocks(text):return re.findall(r"^\x60{3}python\n(.*?)^\x60{3}[ \t]*$",text,re.M|re.S)
checks=[]
runs=[]
def check(label,actual,expected):
    ok=actual==expected
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {label}: actual={actual!r} expected={expected!r}")
def approx(label,value,target):
    if type(value) is not D or not value.is_finite():
        check(label+" finite Decimal",value,"finite Decimal result")
        return
    err=abs(F(value)-F(target))
    bound=max(F(1),abs(F(target)))*F(1,10**26)
    check(label+" rational tolerance",err<=bound,True)
def fv(p,r,n):return F(p)*(1+F(r))**n
def pv(c,r,n):return F(c)/(1+F(r))**n
def run(sec,i,scope):
    code=blocks(docs[sec])[i-1]
    scope.pop("_qa_value",None)
    tree=ast.parse(code)
    if tree.body and isinstance(tree.body[-1],ast.Expr) and not isinstance(tree.body[-1].value,ast.Constant):
        tree.body[-1]=ast.Assign(targets=[ast.Name(id="_qa_value",ctx=ast.Store())],value=tree.body[-1].value)
    out=io.StringIO()
    exc=None
    try:
        with contextlib.redirect_stdout(out):
            exec(compile(ast.fix_missing_locations(tree),f"source:{sec}/{i}","exec"),scope)
    except Exception as error:
        exc=type(error).__name__
    runs.append((sec,i))
    print(f"SOURCE {sec}/{i} sha256={hashlib.sha256(code.encode()).hexdigest()} error={exc} stdout={out.getvalue()!r} last={scope.get('_qa_value')!r}")
    return scope.get("_qa_value"),out.getvalue(),exc
def ok(sec,i,scope,wanted=None):
    v,o,e=run(sec,i,scope)
    check(f"{sec}/{i} execution",e,wanted)
    return v,o
def calc(label,func,args,expected):
    try:v=func(*args)
    except Exception as e:v=type(e).__name__
    approx(label,v,expected)
def exception(label,func,*args,**kwargs):
    try:
        func(*args,**kwargs);return "accepted"
    except Exception as e:return type(e).__name__
print("ENV",platform.python_version(),platform.platform())
with localcontext() as ctx:
    ctx.prec=28;ctx.rounding=ROUND_HALF_EVEN
    s={}
    ok(1,1,s);approx("1 FV",s["value"],fv(10000,".05",10))
    v,_=ok(1,2,s);approx("1 same call",v,fv(10000,".05",10))
    ok(1,3,s);calc("1 end contribution",s["next_balance"],(D(100),D(".05"),D(10)),115)
    ok(1,4,s)
    ok(1,5,s);calc("1 factor",s["discount_factor"],(D(".05"),3),pv(1,".05",3));calc("1 signed PV",s["present_value"],(D(-100),D("-.1"),2),pv(-100,"-.1",2))
    # The introductory discount-factor function reads the caller context.
    for precision,expected in [(6,D("0.333333")),(28,D("0.3333333333333333333333333333"))]:
        with localcontext() as caller:
            caller.prec=precision;caller.clear_flags()
            result=s["discount_factor"](D(2),1)
            check("context-dependent factor "+str(precision),result,expected)
            check("caller flags "+str(precision),(caller.flags[Inexact],caller.flags[Rounded]),(True,True))
    # Independent ordinary-function section; run all fences in source order.
    s={}
    _,o=ok(2,1,s);check("definition does not print",o,"")
    v,o=ok(2,2,s);check("print-only call returns None",v,None);approx("print-only amount",D(o.strip()),fv(10000,".05",10))
    ok(2,3,s);check("placeholder callable",exception("placeholder",s["function_name"]),"accepted")
    ok(2,4,s);ok(2,5,s);ok(2,6,s)
    for name,wanted in [("show_balance","12500\n"),("show_rate","0.05\n")]:
        out=io.StringIO()
        with contextlib.redirect_stdout(out):
            returned=s[name]()
        check(name+" output and return",(out.getvalue(),returned),(wanted,None))
    for i in (7,8):
        v,o=ok(2,i,s);check("started",(v,o),(None,"Model started.\n"))
    v,_=ok(2,9,s);approx("first parameterized call",v,fv(10000,".05",10))
    ok(2,10,s);check("reference distinct from call",s["result"] is s["future_value"],True)
    ok(2,11,s);approx("portfolio sum",s.get("portfolio_value"),fv(10000,".05",10)+fv(5000,".04",10))
    _,o=ok(2,12,s);check("call order",o,"Before call\n10000\nAfter call\n")
    ok(2,13,{},"NameError") # deliberate standalone failure
    ok(2,14,s)
    for n,p,r,t in [(1,10000,".05",10),(2,25000,".04",20),(3,5000,".07",5)]:approx("repeated FV "+str(n),s[f"value_{n}"],fv(p,r,t))
    ok(2,15,s)
    check("missing arg",exception("missing",s["future_value"],D(100),D(".05")),"TypeError")
    check("extra arg",exception("extra",s["future_value"],D(100),D(".05"),2,1),"TypeError")
    _,o=ok(2,16,s);check("loop scenario lines",len(o.splitlines()),3)
    for line,r in zip(o.splitlines(),(".03",".05",".07")):
        expected=f"{D(r):.1%} ${D(fv(50000,r,10).numerator)/D(fv(50000,r,10).denominator):,.2f}"
        check("scenario display",line,expected)
    s["current_balance"]=D(100);s["target_balance"]=D(100)
    _,o=ok(2,17,s);check("inclusive condition",o,"Target reached.\n");check("below target",s["target_reached"](D(99),D(100)),False)
    ok(2,18,s);calc("composition",s["present_value"],(D(144),D(".2"),2),100)
    _,o=ok(2,19,s);approx("nested print",D(o.strip()),fv(10000,".05",10))
    ok(2,20,s)
    for x,w in [(D(1),"positive"),(D(-1),"negative"),(D(0),"zero"),(D("-0"),"zero")]:check("cash sign",s["classify_cash_flow"](x),w)
    for trap in (True,False):
        with localcontext() as caller:
            caller.traps[InvalidOperation]=trap
            for value in (D("NaN"),D("sNaN"),D("Infinity"),D("-Infinity")):
                check("nonfinite sign rejection "+repr(value)+" trap="+str(trap),exception("sign",s["classify_cash_flow"],value),"ValueError")
    check("string sign rejection",exception("sign",s["classify_cash_flow"],"0"),"TypeError")
    ok(2,21,s);calc("signed summation",s["total_cash_flows"],([D(100),D(-25),D(0)],),75);calc("empty sum",s["total_cash_flows"],([],),0)
    good=s["future_value"]
    ok(2,22,s)
    wrong=next(n.name for n in ast.parse(blocks(docs[2])[21]).body if isinstance(n,ast.FunctionDef))
    calc("intentional simple-interest variant",s[wrong],(D(10000),D(".05"),10),15000)
    check("deliberate variant preserves compound definition",s["future_value"] is good,True)
    _,o=ok(2,23,s);approx("worked internal result",s["result"],fv(10000,".05",10));check("worked display",o,"$16,288.95\n")
    check("exact manuscript compound fixture",s["result"],D("16288.94626777441406250000"))
    _,o=ok(2,24,s)
    for line,r in zip(o.splitlines(),(".03",".05",".07")):
        f=fv(10000,r,10);expected=f"Rate: {D(r):.1%} | Future Value: ${D(f.numerator)/D(f.denominator):,.2f}"
        check("worked scenario",line,expected)
    check("worked scenario count",len(o.splitlines()),3)
    # Section 3.3 starts its own sequential namespace.
    s={}
    ok(3,1,s)
    v,_=ok(3,2,s);approx("3 ordinary call",v,fv(10000,".05",10))
    ok(3,3,s)
    v,_=ok(3,4,s);approx("3 repeated signature call",v,fv(10000,".05",10))
    v,_=ok(3,5,s);approx("argument expressions",v,fv(12500,".05",10))
    v,_=ok(3,6,s);approx("deliberately reversed argument binding",v,fv(".05","10000",10))
    ok(3,7,s)
    v,_=ok(3,8,s);approx("literal arguments",v,fv(10000,".05",10))
    ok(3,9,s);approx("variable arguments",s.get("result"),fv(10000,".05",10))
    v,_=ok(3,10,s);approx("different caller names",v,fv(10000,".05",10))
    ok(3,11,s);approx("staged 3-period discount",s["value"],pv(10000,".05",3))
    v,_=ok(3,12,s);approx("keyword mapping",v,fv(10000,".05",10))
    v,_=ok(3,13,s);approx("keyword PV",v,pv(10000,".05",3))
    v,_=ok(3,14,s);approx("mixed binding",v,fv(10000,".05",10))
    ok(3,15,s,"TypeError")
    check("missing required periods",exception("missing",s["future_value"],D(100),D(".05")),"TypeError")
    check("too many positional",exception("extra",s["future_value"],D(100),D(".05"),2,3),"TypeError")
    check("unexpected keyword",exception("unknown",s["future_value"],D(100),periodic_rate=D(".05"),periods=2,unknown=1),"TypeError")
    ok(3,16,s);calc("net flow magnitudes",s["calculate_net_cash_flow"],(D(100),D(125)),-25)
    ok(3,17,s);calc("end vs beginning example",s["next_balance"],(D(100),D(".1"),D(10)),120)
    ok(3,18,s);check("local rebind keeps account",s["account_balance"],D(10000))
    ok(3,19,s);lst=[D(10)];v=s["add_cash_flow"](lst,D(-3));check("caller list mutation",(lst,v),([D(10),D(-3)],None))
    ok(3,20,s);calc("direct PV",s["present_value"],(D(144),D(".2"),2),100)
    ok(3,21,s);calc("end timing",s["next_balance"],(D(100),D(".1"),D(10)),120)
    ok(3,22,s);check("target equality",s["target_reached"](D(100),D(100)),True);check("below",s["target_reached"](D(99),D(100)),False)
    # Project exact source, no new library implementation. Exercises 1–3.
    m=types.ModuleType("qa_financial_functions")
    sys.modules[m.__name__]=m
    ok(14,1,m.__dict__)
    val=m.future_value(D(1000),periodic_rate=D(".05"),periods=2)
    approx("exercise 1/3 known exact value",val,fv(1000,".05",2))
    check("exercise 1 returned type",type(val),D)
    check("exercise 3 rejects positional rate/horizon",exception("keyword-only",m.future_value,D(1000),D(".05"),2),"TypeError")
    check("exercise 3 rejects positional horizon",exception("keyword-only",m.future_value,D(1000),2,periodic_rate=D(".05")),"TypeError")
print(f"TOTAL {sum(checks)}/{len(checks)} predicates; {len(runs)} listing executions; {len(set(runs))} distinct listings")
sys.exit(not all(checks))
