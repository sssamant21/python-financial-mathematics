"""Probe exact Chapter 3.7/3.8 listings, labs, and exercise contracts.
Usage: python check_types_docs.py CHAPTER_DIRECTORY
Run each runtime listing in source order, standalone labs separately.
The intentionally invalid static fixture is compiled, never executed.
Supplemental variants are identified separately.
"""
import ast
import contextlib
from decimal import Decimal as D, localcontext, ROUND_HALF_EVEN, ROUND_DOWN, InvalidOperation, Overflow, Underflow
import doctest
from fractions import Fraction as F
import hashlib
import inspect
import io
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile
import types
from typing import cast, get_type_hints

root=Path(sys.argv[1]).resolve()
checks=[]; listings=[]
def check(label,actual,expected):
    ok=actual==expected
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {label}: actual={actual!r} expected={expected!r}")
def blocks(path):
    return re.findall(r"(?ms)^```python[^\n]*\n(.*?)^```[ \t]*$",path.read_text())
def section(n):
    return next(root.glob(f"3.{n:02}-*.md"))
def run(label,code,s):
    out=io.StringIO()
    exc=None
    try:
        with contextlib.redirect_stdout(out):
            exec(compile(code,label,"exec"),s)
    except Exception as e:
        exc=type(e).__name__+": "+str(e)
    listings.append(label)
    print("SOURCE",label,hashlib.sha256(code.encode()).hexdigest(),"stdout",repr(out.getvalue()),"exception",exc)
    check(label+" execution",exc,None)
    return out.getvalue()
def exception(fn,*args,**kwargs):
    try:
        v=fn(*args,**kwargs)
        return ("returned",str(v))
    except Exception as e:
        return type(e).__name__
def approx(label,v,target):
    ok=type(v) is D and v.is_finite() and abs(F(v)-F(target))<=max(F(1),abs(F(target)))*F(1,10**25)
    check(label,ok,True)
def valuation(label,fn):
    for p,r,n in [("1000",".05",2),("2000",".04",3),("1000","-.1",1),("0",".05",2),("123.456","0",1000),("13.45",".1",0),("17.2","-.125",4)]:
        approx(label+" oracle "+repr((p,r,n)),fn(D(p),D(r),n),F(p)*(1+F(r))**n)
    for p,r,n,want in [
      ("1000",D(".05"),2,"TypeError"),(D(1000),.05,2,"TypeError"),
      (D(1000),D(".05"),True,"TypeError"),(D(1000),D(".05"),2.5,"TypeError"),
      (D(1000),D(".05"),None,"TypeError"),(D(1000),D(".05"),-1,"ValueError"),
      (D(1000),D(".05"),1001,"ValueError"),(D(-1),D(".05"),0,"ValueError"),
      (D(1000),D(-1),0,"ValueError"),(D(1000),D("-1.1"),2,"ValueError")]:
        check(label+" reject "+repr((p,r,n)),exception(fn,p,r,n),want)
    class DerivedDecimal(D): pass
    class DerivedInt(int): pass
    check(label+" exact Decimal subtype",exception(fn,DerivedDecimal("10"),D(".1"),1),"TypeError")
    check(label+" exact int subtype",exception(fn,D(10),D(".1"),DerivedInt(1)),"TypeError")
    for trapped in (True,False):
        with localcontext() as c:
            c.traps[InvalidOperation]=trapped
            for val in ("NaN","sNaN","Infinity","-Infinity"):
                check(label+" principal "+val+str(trapped),exception(fn,D(val),D(".05"),0),"ValueError")
                check(label+" rate "+val+str(trapped),exception(fn,D(1000),D(val),0),"ValueError")
    with localcontext() as c:
        c.prec=3;c.Emax=2;c.Emin=-2
        c.traps[InvalidOperation]=False;c.traps[Overflow]=False;c.traps[Underflow]=False
        for p,r,n in [("900","1",2),("100","-.99999999",2),(".0001","-.9",1),("10","-.99",3)]:
            check(label+" unusable factor/amount "+repr((p,r,n)),exception(fn,D(p),D(r),n),"ValueError")
        check(label+" zero horizon exact",fn(D("1.234567"),D(".1"),0),D("1.234567"))
        check(label+" zero principal allowed",fn(D(0),D("-.9"),1),D(0))
    with localcontext() as c:
        c.prec=3;c.Emax=2;c.Emin=-2;c.traps[Overflow]=True
        check(label+" trapped overflow",exception(fn,D("900"),D("1"),2),"Overflow")
    with localcontext() as c:
        c.prec=6;c.clear_flags()
        v=fn(D("1234.56789"),D(".03456789"),1)
        check(label+" active flags",any(c.flags.values()),True)
        c.prec=28; w=fn(D("1234.56789"),D(".03456789"),1)
        check(label+" active precision dependency",v!=w,True)
        approx(label+" high precision oracle",w,F("1234.56789")*(1+F(".03456789")))

print("ENV",platform.python_version(),platform.platform())
with localcontext() as c:
    c.prec=28;c.rounding=ROUND_HALF_EVEN
    b7=blocks(section(7)); b8=blocks(section(8));s7={};s8={}
    assert len(b7)==11 and len(b8)==4
    for i,code in enumerate(b7[:9],1):
        out=run(f"3.7/{i}",code,s7)
        if i==4:check("3.7 reporting transcript",out,"Amount: 100.00\n")
    for i,code in enumerate(b8[:3],1):
        run(f"3.8/{i}",code,s8)
    l7={}
    out=run("3.7/10 standalone lab",b7[9],l7)
    check("3.7 lab transcript",out,"Future value: 1102.50\nFirst target period: 1\nPASS: typed financial function runtime checks\n")
    l8={"__name__":"docstrings_lab"}
    out=run("3.8/4 module definitions",b8[3],l8)
    check("3.8 import-equivalent silent",out,"")
    valuation("3.7 typed FV",l7["future_value"])
    valuation("3.8 documented FV",l8["future_value"])
    # 3.7 short exercises and chapter-wide 8.
    def signed_cash_diff(inflow:D,outflow:D)->D:
        return inflow-outflow
    for a,b in [(100,80),(100,100),(80,100)]:
        check("3.7 E1 supplemental signed difference",signed_cash_diff(D(a),D(b)),D(a-b))
    check("3.7 annotation identity mismatch",s7["identity_amount"]("1000"),"1000")
    check("3.7 E2 NaN type",type(D("NaN")),D)
    check("3.7 E3 bool int subtype",isinstance(True,int),True)
    check("Ch3 E8 bool guard",exception(l7["future_value"],D(10),D(".1"),True),"TypeError")
    check("Ch3 E8 negative count guard",exception(l7["future_value"],D(10),D(".1"),-1),"ValueError")
    check("Ch3 E8 annotation accepts Decimal rate",get_type_hints(l7["future_value"])["periodic_rate"],D)
    target=l7["first_target_period"]
    for seq,t,want in [([D(100),D(110),D(121)],D(110),1),((D(100),),D(100),0),([],D(100),None),([D(-5),D(-1)],D(0),None),([D(-5),D(-1)],D(-2),1)]:
        check("3.7 E4 first qualifying index "+repr(seq),target(seq,t),want)
    for bad in ("100",b"100",bytearray(b"1"),{D(100)},iter([D(100)]),[D(100),1],[D(100),"2"]):
        check("3.7 target wrong sequence or later item "+repr(type(bad)),exception(target,bad,D(50)),"TypeError")
    for trapped in (False,True):
        with localcontext() as c:
            c.traps[InvalidOperation]=trapped
            for bad in ("NaN","sNaN","Infinity","-Infinity"):
                check("3.7 invalid later item "+bad+str(trapped),exception(target,[D(100),D(bad)],D(50)),"ValueError")
                check("3.7 invalid target "+bad+str(trapped),exception(target,[],D(bad)),"ValueError")
    check("3.7 target type guard",exception(target,[D(100)],100),"TypeError")
    check("3.7 E5 aliases same type",s7["Amount"] is s7["PeriodicRate"],True)
    approx("3.7 E5 swapped inputs accepted but wrong",s7["one_period_amount"](D(".05"),D(1000)),F(".05")*(1+F(1000)))
    check("3.7 E6 wrong principal",exception(l7["future_value"],"100",D(".1"),1),"TypeError")
    check("3.7 E6 negative period",exception(l7["future_value"],D(100),D(".1"),-1),"ValueError")
    next_balance=s7["next_balance"]
    for timing in ("end","beginning"):
        for r in (".05","0","-.1"):
            approx("3.7 E7 timing "+timing+r,next_balance(D(1000),D(r),contribution=D(100),timing=timing),
                F(1000)*(1+F(r))+F(100)*(1+F(r) if timing=="beginning" else 1))
    check("3.7 E7 keyword-only",exception(next_balance,D(1000),D(".05"),D(100),"end"),"TypeError")
    check("3.7 E7 invalid timing",exception(next_balance,D(1000),D(".05"),timing="monthly"),"ValueError")
    class PretendsEnd:
        def __eq__(self,other):return other=="end"
    check("3.7 E7 nonstring timing pretending valid",exception(next_balance,D(1000),D(".05"),timing=PretendsEnd()),"TypeError")
    check("3.7 E9 cast does not parse",type(cast(D,"1000")),str)
    # 3.8 examples and section exercises.
    check("3.8 E1 signed difference",s8["signed_difference"](D(90),D(100)),D(-10))
    check("3.8 E1 source docstring",inspect.getdoc(s8["signed_difference"]).startswith("Return ending amount"),True)
    t=doctest.DocTestFinder().find(s8["net_cash_flow"],name="net_cash_flow",globs=s8)
    runner=doctest.DocTestRunner()
    for case in t: runner.run(case)
    check("3.8 net cash flow exact doctest",runner.summarize(),doctest.TestResults(0,1))
    check("3.8 E3 zero principal",l8["future_value"](D(0),D(".05"),10),D(0))
    # Supplemental exercise doctest: use the exact lab function.
    example=doctest.DocTestParser().get_doctest(
        '>>> future_value(Decimal("0"), Decimal("0.05"), 10) == Decimal("0")\nTrue\n',
        l8,"zero_principal","supplemental",0)
    result=doctest.DocTestRunner().run(example)
    check("3.8 E3 supplemental zero-principal doctest",result,doctest.TestResults(0,1))
    # Supplemental fixed rounding-policy example at the reporting boundary.
    raw=D("1102.505")
    check("3.8 E6 supplemental half-even quantization",raw.quantize(D(".01"),rounding=ROUND_HALF_EVEN),D("1102.50"))
    check("3.8 E6 supplemental raw amount unchanged",raw,D("1102.505"))
    check("3.8 E4 infinity",exception(l8["future_value"],D("Infinity"),D(".05"),1),"ValueError")
    doc=inspect.getdoc(l8["future_value"])
    check("3.8 exact repr documented","Exact Decimal" in doc or "exact Decimal" in doc,True)
    check("3.8 result guard documented","unusable" in doc,True)
    check("3.8 context flags documented","flags" in doc,True)
    l8["run_contract_checks"]()
    with tempfile.TemporaryDirectory() as folder:
        tmp=Path(folder)
        typed=tmp/"type_hints_lab.py";typed.write_text(b7[9])
        docfile=tmp/"docstrings_lab.py";docfile.write_text(b8[3])
        invalid=tmp/"type_hints_bad_calls.py";invalid.write_text(b7[10])
        parsed=ast.parse(invalid.read_text())
        check("3.7/11 static-only fixture compilation",isinstance(compile(parsed,str(invalid),"exec"),types.CodeType),True)
        check("3.7/11 static-only call count",sum(isinstance(x,ast.Expr) and isinstance(x.value,ast.Call) for x in parsed.body),3)
        print("STATIC-ONLY",hashlib.sha256(b7[10].encode()).hexdigest(),"not executed")
        def command(label,*args):
            p=subprocess.run([sys.executable,*args],cwd=tmp,text=True,capture_output=True,timeout=30)
            print("COMMAND",label,repr(args),"rc",p.returncode,"stdout",repr(p.stdout),"stderr",repr(p.stderr))
            return p
        p=command("3.8 direct execution",docfile.name)
        check("3.8 direct code",p.returncode,0)
        check("3.8 direct output",p.stdout,"PASS: 5 docstring examples\nPASS: financial contract boundary checks\n")
        p=command("3.8 silent import","-c","import docstrings_lab")
        check("3.8 import",p.returncode,0);check("3.8 import stdout",p.stdout,"")
        p=command("3.8 -OO docstring check","-OO","-c","import docstrings_lab; print(docstrings_lab.future_value.__doc__ is None)")
        check("3.8 -OO removes docs",p.stdout,"True\n")
        p=command("3.8 exact doctest","-m","doctest","-v",docfile.name)
        check("3.8 doctest code",p.returncode,0)
        check("3.8 doctest five examples","5 passed and 0 failed" in p.stdout,True)
        defect=b8[3].replace('== Decimal("1102.50")\n    True','== Decimal("1102.50")\n    False',1)
        check("3.8 drift expected change",defect!=b8[3],True)
        (tmp/"wrong_expected.py").write_text(defect)
        p=command("3.8 E7 intentional expected-output defect","-m","doctest","wrong_expected.py")
        check("3.8 defective doctest rejected",p.returncode,1)
        drift=b8[3].replace("No intermediate contributions, withdrawals, fees, taxes, inflation","Beginning-of-period contributions are supported. No withdrawals, fees, taxes, inflation",1)
        check("3.8 prose drift changed",drift!=b8[3],True)
        (tmp/"wrong_prose.py").write_text(drift)
        p=command("3.8 E7 prose-only drift","-m","doctest","wrong_prose.py")
        check("3.8 prose-only mismatch not exposed by examples",p.returncode,0)
        # E8: deliberately narrow the cap in a disposable variant.
        altered=b8[3].replace("0 through 1000","0 through 12").replace("0 <= periods <= 1000","0 <= periods <= 12").replace("between 0 and 1000","between 0 and 12")
        scope={"__name__":"horizon_variant"};exec(compile(altered,"supplemental horizon variant","exec"),scope)
        check("3.8 E8 supplemental cap 12",scope["future_value"](D(100),D(0),12),D(100))
        check("3.8 E8 supplemental cap 13",exception(scope["future_value"],D(100),D(0),13),"ValueError")
    # Chapter-wide 9 is the fixed-policy project rather than the active-context labs.
    project=types.ModuleType("financial_functions")
    run("3.14 exact project library",blocks(section(14))[0],project.__dict__)
    pv=project.present_value
    check("Ch3 E9 PV time zero",pv(D(144),periodic_rate=D(".2"),periods=2),D(100))
    check("Ch3 E9 zero horizon",pv(D("1.23456789"),periodic_rate=D(".2"),periods=0),D("1.23456789"))
    for p,r,n,want in [("144",D(".2"),2,"TypeError"),(D(144),D("NaN"),0,"ValueError"),(D(144),D(".2"),True,"TypeError"),(D(144),D(".2"),1001,"ValueError"),(D(-1),D(".2"),0,"ValueError")]:
        check("Ch3 E9 rejected "+repr((p,r,n)),exception(pv,p,periodic_rate=r,periods=n),want)
    with localcontext() as outer:
        outer.prec=3;outer.rounding=ROUND_DOWN;outer.Emax=2;outer.Emin=-2
        outer.clear_flags()
        before=(outer.prec,outer.rounding,outer.Emax,outer.Emin,dict(outer.flags),dict(outer.traps))
        x=pv(D(144),periodic_rate=D(".2"),periods=2)
        after=(outer.prec,outer.rounding,outer.Emax,outer.Emin,dict(outer.flags),dict(outer.traps))
        check("Ch3 E9 fixed context result",x,D(100));check("Ch3 E9 caller context unchanged",before,after)
    # Underflow of a positive accumulated factor inside fixed exponent policy.
    rate=D("-0."+"9"*1001)
    check("Ch3 E9 unusable fixed growth factor",exception(pv,D(1),periodic_rate=rate,periods=1000),"ArithmeticError")
print("TOTAL",sum(checks),"/",len(checks),"EXACT_LISTINGS",len(listings))
sys.exit(not all(checks))
