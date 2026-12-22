"""Exact source checks for 3.11/3.12, plus explicitly supplemental probes.
Usage: python check_composition_reproducibility.py CHAPTER_DIR
No network or manuscript writes. Run without -O.
"""
import contextlib
import decimal as dec
from decimal import Decimal as D
from fractions import Fraction as F
import doctest
import hashlib
import importlib.util
import io
from pathlib import Path
import re
import subprocess
import sys
import tempfile

root = Path(sys.argv[1])
assert __debug__
passed = failed = 0

def check(label, ok):
    global passed, failed
    passed += bool(ok)
    failed += not ok
    print("PASS" if ok else "FAIL", label)

def raises(label, kind, fun, *args, **kwargs):
    try:
        fun(*args, **kwargs)
    except Exception as exc:
        check(label+" -> "+type(exc).__name__, type(exc) is kind)
    else:
        check(label+" -> no error", False)

def fences(n):
    p = next(root.glob(f"3.{n:02}-*.md"))
    return re.findall(r"(?ms)^\x60\x60\x60python[^\n]*\n(.*?)^\x60\x60\x60[ \t]*$", p.read_text())

def snap(c):
    return (c.prec,c.rounding,c.Emin,c.Emax,c.capitals,c.clamp,dict(c.traps),dict(c.flags))

def close(actual, exact, tol=F(1,10**24)):
    return actual.is_finite() and abs(F(actual)-exact) <= max(F(1),abs(exact))*tol

def compile_exact(code, name):
    print("SOURCE",name,hashlib.sha256(code.encode()).hexdigest())
    return compile(code,name,"exec")

class IntChild(int): pass
class DecimalChild(D): pass

def controlled(prec=28):
    return dec.Context(prec=prec,rounding=dec.ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[dec.InvalidOperation,dec.DivisionByZero,dec.Overflow])

a,b = fences(11),fences(12)
assert len(a)==4 and len(b)==2
with tempfile.TemporaryDirectory() as d:
    tmp=Path(d)
    mods={}
    codes={"composition_lab":a[3],"reproducibility_lab":b[1],"financial_functions":fences(14)[0],
           "chapter03_solutions":re.findall(r"(?ms)^\x60\x60\x60python[^\n]*\n(.*?)^\x60\x60\x60[ \t]*$",next((root/"solutions").glob("3.15-*.md")).read_text())[0]}
    for name,source in codes.items():
        compile_exact(source,name)
        (tmp/(name+".py")).write_text(source)
        sys.path.insert(0,str(tmp))
        spec=importlib.util.spec_from_file_location(name,tmp/(name+".py"))
        mod=importlib.util.module_from_spec(spec)
        sys.modules[name]=mod
        spec.loader.exec_module(mod)
        mods[name]=mod
    c,r,p=map(mods.get,("composition_lab","reproducibility_lab","financial_functions"))
    with dec.localcontext(controlled()):
        ns={}
        for i,code in enumerate(a[:3],1):
            exec(compile_exact(code,f"3.11 listing {i}"),ns)
            if i<3:
                check(f"3.11 listing {i} exact growth",ns["growth"]==D("1.05"))
            else:
                check("3.11 exact fee timing",ns["fee_before_growth"]==D("1039.50") and ns["fee_after_growth"]==D("1040"))
        # The fee illustration is now copyable without the prior import.
        try:
            standalone={}
            exec(compile(a[2],"fee listing alone","exec"),standalone)
            check("fee listing standalone exact results",standalone["fee_after_growth"]==D("1040") and standalone["fee_before_growth"]==D("1039.50"))
        except Exception as exc:
            check("fee listing standalone -> "+type(exc).__name__,False)
        example=compile_exact(b[0],"3.12 precision demonstration")
        for hostile in (False,True):
            with dec.localcontext(controlled()) as outer:
                if hostile:
                    outer.rounding=dec.ROUND_UP
                    outer.prec=2
                    outer.Emin=-1
                    outer.Emax=1
                    outer.traps[dec.Inexact]=True
                    outer.traps[dec.Rounded]=True
                    outer.flags[dec.Overflow]=True
                before=snap(outer)
                try:
                    ns2={}
                    exec(example,ns2)
                    check(f"precision demonstration hostile={hostile}",ns2["low_precision"]==D("33.3333") and ns2["high_precision"]==D("33.33333333333333333333333333"))
                except Exception as exc:
                    check(f"precision demonstration hostile={hostile} -> {type(exc).__name__}",False)
                check(f"precision example restores caller hostile={hostile}",dec.getcontext() is outer and snap(outer)==before)
        for name,nd,expected in [("composition_lab",4,"Present value: 1000.00\nPASS: 4 doctests and composition checks\n"),("reproducibility_lab",2,"Present value: 100.00\nPASS: 2 doctests and reproducibility checks\n")]:
            result=subprocess.run([sys.executable,str(tmp/(name+".py"))],cwd=tmp,capture_output=True,text=True,timeout=30)
            check(name+" exact direct stdout",result.returncode==0 and result.stdout==expected and not result.stderr)
            result=subprocess.run([sys.executable,"-c","import "+name],cwd=tmp,capture_output=True,text=True,timeout=30)
            check(name+" silent import",result.returncode==0 and not result.stdout and not result.stderr)
            ds=doctest.testmod(mods[name])
            check(name+" doctest count",ds.failed==0 and ds.attempted==nd)
        result=subprocess.run([sys.executable,str(tmp/"chapter03_solutions.py")],cwd=tmp,capture_output=True,text=True,timeout=30)
        check("exact companion suite",result.returncode==0 and "Ran 7 tests" in result.stderr and "OK" in result.stderr)
        print(result.stderr)
        # Fraction oracle for nominal conversion, staged discount and wrapper.
        for amount,j,m,n in [("104.04",".08",4,2),("1126.825030131969720661201",".12",12,12),("125",".25",1,1),("900","-.1",1,1),("1000","-.2",4,2),("7.125",".037",12,17),("1.23456",".001",366,1000),("7","0",1,1000),("0",".2",4,10),("3","-2",4,5),("12",".07",4,0)]:
            periodic=F(j)/m
            factor=1/(1+periodic)**n
            exp=F(amount)*factor
            rate=c.periodic_rate_from_nominal(D(j),periods_per_year=m)
            df=c.discount_factor(rate,periods=n)
            staged=c.apply_factor(D(amount),factor=df)
            nested=c.apply_factor(D(amount),factor=c.discount_factor(c.periodic_rate_from_nominal(D(j),periods_per_year=m),periods=n))
            wrapped=c.present_value_from_nominal(D(amount),nominal_annual_rate=D(j),periods_per_year=m,periods=n)
            check(f"conversion {j}/{m}",close(rate,periodic))
            check(f"discount {j}/{m},{n}",close(df,factor))
            check(f"staged exact-rational {amount},{j},{m},{n}",close(staged,exp))
            check(f"nested/staged same {amount},{j},{n}",nested==staged)
            check(f"wrapper exact-rational {amount},{j},{n}",close(wrapped,exp))
            if n: check(f"wiring wrapper/staged {amount},{j},{n}",wrapped==staged)
        def wrap(amount=D("100"),rate=D(".12"),freq=12,n=1):
            return c.present_value_from_nominal(amount,nominal_annual_rate=rate,periods_per_year=freq,periods=n)
        def fixed(amount=D("100"),rate=D(".12"),n=1):
            return r.fixed_present_value(amount,periodic_rate=rate,periods=n)
        for f in (wrap,fixed):
            for val in ("1",1,True,1.0,None,DecimalChild("1")):
                raises(f.__name__+" amount "+repr(val),TypeError,f,amount=val,n=0)
            for val in (D("NaN"),D("sNaN"),D("Infinity"),D("-Infinity"),D("-1")):
                raises(f.__name__+" amount "+repr(val),ValueError,f,amount=val,n=0)
            for val in ("1",1,True,1.0,None,DecimalChild("1")):
                raises(f.__name__+" rate "+repr(val),TypeError,f,rate=val,n=0)
            for val in (D("NaN"),D("sNaN"),D("Infinity"),D("-Infinity")):
                raises(f.__name__+" rate "+repr(val),ValueError,f,rate=val,n=0)
            for val in (False,1.5,D(1),"1",None,IntChild(1)):
                raises(f.__name__+" horizon "+repr(val),TypeError,f,n=val)
            for val in (-1,1001):
                raises(f.__name__+" horizon "+repr(val),ValueError,f,n=val)
        for val in (False,1.5,D(1),"1",None,IntChild(1)):
            raises("wrapper frequency "+repr(val),TypeError,wrap,freq=val,n=0)
        for val in (0,367,-1):
            raises("wrapper frequency "+repr(val),ValueError,wrap,freq=val,n=0)
        for val in (D("-12"),D("-12.1")):
            raises("invalid nominal cutoff "+str(val),ValueError,wrap,rate=val,n=0)
        for val in (D("-1"),D("-1.1")):
            raises("fixed rate domain "+str(val),ValueError,fixed,rate=val,n=0)
        for val in ("1",1,True,1.0,None,DecimalChild("1")):
            raises("factor representation "+repr(val),TypeError,c.apply_factor,D("100"),factor=val)
        for val in (D("NaN"),D("sNaN"),D("Infinity"),D("-Infinity"),D("0"),D("-1")):
            raises("factor domain "+repr(val),ValueError,c.apply_factor,D("100"),factor=val)
        for val in ("1",1,True,1.0,None,DecimalChild("1")):
            raises("factor rate representation "+repr(val),TypeError,c.discount_factor,val,periods=0)
        for val in (D("NaN"),D("sNaN"),D("Infinity"),D("-Infinity"),D("-1")):
            raises("factor rate domain "+repr(val),ValueError,c.discount_factor,val,periods=0)
        # Supplemental rewrite and evaluation order: do not replace original wrapper.
        def nested_wrap(amount,rate,freq,n):
            return c.apply_factor(amount,factor=c.discount_factor(c.periodic_rate_from_nominal(rate,periods_per_year=freq),periods=n))
        raises("wrapper amount-first on double-invalid inputs",TypeError,wrap,amount="100",freq=0)
        raises("nested frequency-first on double-invalid inputs",ValueError,nested_wrap,"100",D(".12"),0,1)
        long_amount=D("1234567890.12345678901234567890123456789")
        check("wrapper validates then returns original at zero horizon",wrap(amount=long_amount,n=0) is long_amount)
        check("nested zero-horizon multiplication changes long input",nested_wrap(long_amount,D(".12"),12,0)!=long_amount)
        check("fixed zero horizon original object",fixed(amount=long_amount,n=0) is long_amount)
        good=wrap(amount=D("1126.825030131969720661201"),n=12)
        bad=c.apply_factor(D("1126.825030131969720661201"),factor=c.discount_factor(D(".12"),periods=12))
        check("wrong nominal usage substantially discounts",close(good,F(1000)) and close(bad,F("1126.825030131969720661201")/(1+F(".12"))**12) and bad<good)
        print("wrong nominal reuse PV",bad)
        check("negative nominal compared to zero",wrap(rate=D("-.12"),n=1)>wrap(rate=D(0),n=1)==100)
        orig=D("2.345")
        check("supplemental early cent rounding",orig.quantize(D(".01"))*2==D("4.68") and orig*2==D("4.690"))
        def print_only(x): print(x)
        with contextlib.redirect_stdout(io.StringIO()) as stream:
            v=print_only(D("100"))
        check("supplemental print return None",v is None and stream.getvalue()=="100\n")
        raises("printing result cannot be used as amount",TypeError,c.apply_factor,v,factor=D("1"))
        # Exact source plus controllably hostile ambient policies.
        cases=[("1000",".037",17),("125",".25",1),("144",".2",2),("900","-.1",1),("101.25","-.33",10),("1000",".001",1000),("0",".2",1),("100","0",2),("5.501","-.001",0)]
        reference={}
        for amt,rate,n in cases:
            out=fixed(D(amt),D(rate),n)
            reference[amt,rate,n]=out
            check("fixed rational "+repr((amt,rate,n)),close(out,F(amt)/(1+F(rate))**n,F(1,10**36)))
        for rounding in (dec.ROUND_UP,dec.ROUND_DOWN,dec.ROUND_FLOOR,dec.ROUND_CEILING):
            with dec.localcontext(controlled(3)) as outer:
                outer.rounding=rounding
                outer.Emax=2;outer.Emin=-2
                outer.clamp=1;outer.capitals=0
                for sig in outer.traps: outer.traps[sig]=True
                outer.flags[dec.Inexact]=True;outer.flags[dec.Overflow]=True
                before=snap(outer)
                for amt,rate,n in reversed(cases):
                    out=fixed(D(amt),D(rate),n)
                    check(f"caller {rounding} scenario {(amt,rate,n)}",out.as_tuple()==reference[amt,rate,n].as_tuple())
                check("all caller fields flags and identity "+rounding, snap(outer)==before and dec.getcontext() is outer)
                raises("fixed overflow "+rounding,dec.Overflow,fixed,D("100"),D("1e999999"),2)
                check("context after internal overflow "+rounding,snap(outer)==before and dec.getcontext() is outer)
                raises("fixed sNaN validation "+rounding,ValueError,fixed,D("100"),D("sNaN"),0)
                check("context after validation failure "+rounding,snap(outer)==before and dec.getcontext() is outer)
                raises("fixed wrong type validation "+rounding,TypeError,fixed,"100",D(".1"),0)
                check("context after type failure "+rounding,snap(outer)==before and dec.getcontext() is outer)
        dc=dec.DefaultContext
        old=snap(dc)
        try:
            dc.prec=2;dc.rounding=dec.ROUND_UP;dc.Emin=-1;dc.Emax=1;dc.capitals=0;dc.clamp=1
            for sig in dc.traps:dc.traps[sig]=True;dc.flags[sig]=True
            before=snap(dc)
            check("changed DefaultContext does not leak into fixed policy",fixed()==r.fixed_present_value(D("100"),periodic_rate=D(".12"),periods=1) and close(fixed(),F(100)/(1+F(".12")),F(1,10**36)))
            check("DefaultContext unchanged during call",snap(dc)==before)
        finally:
            dc.prec,dc.rounding,dc.Emin,dc.Emax,dc.capitals,dc.clamp=old[:6]
            for sig,v in old[6].items():dc.traps[sig]=v
            for sig,v in old[7].items():dc.flags[sig]=v
        check("DefaultContext restored by harness",snap(dc)==old)
        # Fixed-model numeric bounds, not a universal accuracy guarantee.
        with dec.localcontext(controlled()) as outer:
            prev=snap(outer)
            raises("fixed zero growth underflow guard",ArithmeticError,fixed,D("1"),D("-0."+"9"*1001),1000)
            check("caller after fixed underflow guard",snap(outer)==prev and dec.getcontext() is outer)
            check("fixed finite final underflow intentionally permitted",fixed(D("1e-999999"),D("1e100"),2)==0)
            check("caller after permitted finite zero",snap(outer)==prev)
        with dec.localcontext(dec.Context(prec=3,Emin=-2,Emax=2,rounding=dec.ROUND_HALF_EVEN,capitals=1,clamp=0,flags=[],traps=[])) as narrow:
            raises("nominal rounding at -1",ArithmeticError,c.periodic_rate_from_nominal,D("-11.999"),periods_per_year=12)
            raises("growth zero",ArithmeticError,c.discount_factor,D("-.99999"),periods=2)
            raises("growth overflow",ArithmeticError,c.discount_factor,D("9"),periods=3)
            raises("reciprocal overflow",ArithmeticError,c.discount_factor,D("-.99"),periods=2)
            raises("final factor multiplication overflow",ArithmeticError,c.apply_factor,D("900"),factor=D("4"))
            narrow.clear_flags()
            check("finite zero permitted with Underflow flag",c.apply_factor(D(".0001"),factor=D(".1"))==0 and narrow.flags[dec.Underflow])
            check("tiny rate loss permitted",c.periodic_rate_from_nominal(D(".0001"),periods_per_year=366)==0)
            narrow.traps[dec.Overflow]=True
            raises("ambient trapped overflow propagates",dec.Overflow,c.apply_factor,D("900"),factor=D("4"))
        # Supplemental global/deterministic side-effect/copy demonstrations.
        global_rate=D(".05")
        def hidden_rate(a):return a/(1+global_rate)
        one=hidden_rate(D("100"))
        global_rate=D(".1")
        check("hidden rate changes identical explicit call",one!=hidden_rate(D("100")))
        for setting in (6,40):
            with dec.localcontext(controlled(setting)):
                exact= F(1000)/(1+F(".037"))**17
                check(f"supplemental changed precision {setting}",close(D(1000)/(1+D(".037"))**17,exact,F(1,10**(setting-2))))
        log=[]
        def side_effect(a):log.append(a);return a
        check("deterministic return with caller-visible mutation",side_effect(D("4"))==side_effect(D("4")) and log==[D("4"),D("4")])
        shared=[D("1")]
        def append_locally(values):values.append(D("2"))
        append_locally(shared)
        check("local parameter alias mutates list",shared==[D(1),D(2)])
        # The existing answer-14 test should control its staged numeric multiplication.
        # Invoke just this historical method under deliberately hostile caller settings.
        with dec.localcontext(controlled(3)) as outer:
            outer.Emin=-1;outer.Emax=1
            outer.rounding=dec.ROUND_UP
            outer.traps[dec.Rounded]=True
            outer.flags[dec.Inexact]=True
            before=snap(outer)
            method=mods["chapter03_solutions"].TestChapter03Solutions("test_quarterly_conversion_and_composition")
            try:
                method.test_quarterly_conversion_and_composition()
                check("answer 14 native method under restrictive caller",True)
            except Exception as exc:
                check("answer 14 native method under restrictive caller -> "+type(exc).__name__,False)
            check("answer 14 method preserves caller state",snap(outer)==before and dec.getcontext() is outer)
        # Project answer 14: independently computed value, tolerance for staged vs wrapper.
        rate=p.periodic_rate_from_nominal(D(".08"),periods_per_year=4)
        factor=p.discount_factor(rate,periods=2)
        direct=p.present_value_from_nominal(D("104.04"),nominal_annual_rate=D(".08"),periods_per_year=4,periods=2)
        with dec.localcontext(controlled(40)):
            staged=D("104.04")*factor
            check("project answer 14 staged/wrapper",abs(staged-direct)<=D("1e-30") and direct==100 and close(staged,F(100),F(1,10**36)))
        with dec.localcontext(controlled(5)) as outer:
            outer.rounding=dec.ROUND_DOWN
            outer.traps[dec.Inexact]=True
            outer.flags[dec.Inexact]=True
            before=snap(outer)
            value=p.present_value(D("1000"),periodic_rate=D(".037"),periods=17)
            check("project answer 17 value",value==reference["1000",".037",17])
            check("project answer 17 context",snap(outer)==before and dec.getcontext() is outer)

print(f"SUMMARY {passed}/{passed+failed} predicates passed; {failed} failed")
sys.exit(bool(failed))
