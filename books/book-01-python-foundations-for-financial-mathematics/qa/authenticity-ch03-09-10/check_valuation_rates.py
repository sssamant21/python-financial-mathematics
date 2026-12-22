"""Exact fenced-source probes and separate supplemental oracles.
Usage: python check_valuation_rates.py CHAPTER_DIR
Standard library only; run without -O. No external data or source writes.
"""
from decimal import Decimal as D, Context, Inexact, Overflow, Underflow, localcontext, getcontext
from fractions import Fraction as F
from pathlib import Path
import doctest
import hashlib
import importlib.util
import re
import subprocess
import sys
import tempfile

root = Path(sys.argv[1])
assert __debug__
total = failed = 0

def check(label, condition):
    global total, failed
    total += 1
    failed += not condition
    print("PASS" if condition else "FAIL", label)

def raises(label, kind, fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except Exception as exc:
        check(label + " -> " + type(exc).__name__, type(exc) is kind)
    else:
        check(label + " -> no exception", False)

def fences(path):
    return re.findall(r"(?ms)^\x60\x60\x60python[^\n]*\n(.*?)^\x60\x60\x60[ \t]*$", path.read_text())

def path(n):
    return next(root.glob(f"3.{n:02}-*.md"))

def amount_close(actual, expected):
    # Relative/absolute tolerance only for ordinary-context fixtures.
    return actual.is_finite() and abs(F(actual)-expected) <= max(F(1), abs(expected))*F(1,10**25)

def rate_close(actual, expected):
    return amount_close(actual, expected)

def snapshot(c):
    return (c.prec, c.rounding, c.Emin, c.Emax, c.capitals, c.clamp, dict(c.traps), dict(c.flags))

class IntChild(int):
    pass

class DecimalChild(D):
    pass

with tempfile.TemporaryDirectory() as t:
    tmp = Path(t)
    sources = {
        "pv_fv_lab": fences(path(9))[0],
        "rate_discounting_lab": fences(path(10))[0],
        "factor_caller": fences(path(10))[1],
        "financial_functions": fences(path(14))[0],
        "chapter03_solutions": fences(next((root/"solutions").glob("3.15-*.md")))[0],
    }
    assert len(fences(path(9))) == 1 and len(fences(path(10))) == 2
    modules = {}
    for name, code in sources.items():
        file = tmp / (name + ".py")
        file.write_text(code)
        print("SOURCE", name, hashlib.sha256(code.encode()).hexdigest())
        compile(code, str(file), "exec")
        if name == "factor_caller":
            continue
        sys.path.insert(0,str(tmp))
        spec = importlib.util.spec_from_file_location(name, file)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        spec.loader.exec_module(mod)
        modules[name] = mod
    p, r, project = (modules[k] for k in ("pv_fv_lab","rate_discounting_lab","financial_functions"))
    expected_outputs = {
        "pv_fv_lab": "Future value: 1102.50\nRecovered present value: 1000.00\nPASS: 4 doctests and valuation checks\n",
        "rate_discounting_lab": "Monthly effective rate: 1.00%\nEffective annual rate: 12.682503%\nTwo-period discount factor: 0.90702948\nPASS: 6 doctests and rate/factor checks\n",
        "factor_caller": "",
    }
    for name, output in expected_outputs.items():
        result = subprocess.run([sys.executable, str(tmp/(name+".py"))], cwd=tmp, capture_output=True, text=True, timeout=30)
        check(name+" exact script output", result.returncode==0 and result.stdout==output and not result.stderr)
        if name != "factor_caller":
            result = subprocess.run([sys.executable,"-c","import "+name],cwd=tmp,capture_output=True,text=True,timeout=30)
            check(name+" silent import", result.returncode==0 and not result.stdout and not result.stderr)
            dt = doctest.testmod(modules[name])
            check(name+" exact doctests", dt.failed==0 and dt.attempted==(4 if name=="pv_fv_lab" else 6))
    result = subprocess.run([sys.executable,str(tmp/"chapter03_solutions.py")],cwd=tmp,capture_output=True,text=True,timeout=30)
    check("exact companion test module",result.returncode==0 and "OK" in result.stderr)
    print(result.stdout,result.stderr)
    with localcontext(Context(prec=28)) as ctx:
        for a, rate, n in [("1000","0.05",2),("2000","0.04",3),("2249.728","0.04",3),("144","0.2",2),("125",".25",1),("900","-0.1",1),("1234.56","0.037",17),("101.01","-0.37",7),("0","0.13",5),("1000","0",1000),("123.456789","0.1",0),("7","0.001",1000)]:
            growth = (1+F(rate))**n
            for fn, exp in ((p.future_value,F(a)*growth),(p.present_value,F(a)/growth)):
                check(f"{fn.__name__} {a},{rate},{n}",amount_close(fn(D(a),periodic_rate=D(rate),periods=n),exp))
            for fn,exp in ((r.accumulation_factor,growth),(r.discount_factor,1/growth)):
                check(f"{fn.__name__} {rate},{n}",rate_close(fn(D(rate),periods=n),exp))
        for j,m in [("0.08",4),("0.12",12),("0.05",1),("0",366),("-2",4),("-11.9",12),("0.1234",366)]:
            q=r.periodic_rate_from_nominal(D(j),periods_per_year=m)
            check(f"nominal {j}/{m}",rate_close(q,F(j)/m))
        for rate,m in [("0.02",4),("0.01",12),("0",366),("-0.01",12),("0.05",1),("0.001",366)]:
            check(f"annual {rate},{m}",rate_close(r.effective_annual_rate(D(rate),periods_per_year=m),(1+F(rate))**m-1))
        # independently calculated chapter-wide results against actual project
        for fn,a,rate,n,expected in [(project.future_value,"2000","0.04",3,F(2249728,1000)),(project.present_value,"144","0.2",2,F(100)),(project.future_value,"1000","-0.1",1,F(900)),(project.present_value,"900","-0.1",1,F(1000))]:
            check("project "+fn.__name__+" "+a, F(fn(D(a),periodic_rate=D(rate),periods=n))==expected)
        check("project quarterly",project.periodic_rate_from_nominal(D("0.08"),periods_per_year=4)==D(".02"))
        check("project annual",project.effective_annual_rate(D(".02"),periods_per_year=4)==D(".08243216"))
        for val in (D("0"),D("123.456789123456789123456789123456789")):
            for fn in (p.future_value,p.present_value):
                check("zero horizon preserves object and scale "+fn.__name__,fn(val,periodic_rate=D(".03"),periods=0) is val)
        for fn in (p.future_value,p.present_value):
            for bad in ("1000",1000,1.0,True,None,DecimalChild("1")):
                raises(fn.__name__+" amount "+repr(bad),TypeError,fn,bad,periodic_rate=D(".05"),periods=0)
            for bad in (D("-1"),D("NaN"),D("sNaN"),D("Infinity"),D("-Infinity")):
                raises(fn.__name__+" amount "+repr(bad),ValueError,fn,bad,periodic_rate=D(".05"),periods=0)
            for bad in (True,1.5,D("1"),"1",None,IntChild(1)):
                raises(fn.__name__+" horizon "+repr(bad),TypeError,fn,D("0"),periodic_rate=D(".05"),periods=bad)
            for bad in (-1,1001):
                raises(fn.__name__+" horizon "+repr(bad),ValueError,fn,D("0"),periodic_rate=D(".05"),periods=bad)
            for bad in (".05",.05,True,None,DecimalChild(".05")):
                raises(fn.__name__+" rate "+repr(bad),TypeError,fn,D("0"),periodic_rate=bad,periods=0)
            for bad in (D("-1"),D("-1.01"),D("NaN"),D("sNaN"),D("Infinity"),D("-Infinity")):
                raises(fn.__name__+" rate "+repr(bad),ValueError,fn,D("0"),periodic_rate=bad,periods=0)
            raises(fn.__name__+" positional rate/horizon",TypeError,fn,D("1"),D(".05"),2)
        for fn in (r.accumulation_factor,r.discount_factor,r.effective_annual_rate,r.periodic_rate_from_nominal):
            key = "periods" if fn in (r.accumulation_factor,r.discount_factor) else "periods_per_year"
            minimum = 0 if key=="periods" else 1
            maxn = 1000 if key=="periods" else 366
            for bad in (True,1.5,D("1"),"1",None,IntChild(1)):
                raises(fn.__name__+" count "+repr(bad),TypeError,fn,D(".05"),**{key:bad})
            for bad in (minimum-1,maxn+1):
                raises(fn.__name__+" count "+repr(bad),ValueError,fn,D(".05"),**{key:bad})
            for bad in (".05",.05,True,None,DecimalChild(".05")):
                raises(fn.__name__+" rate "+repr(bad),TypeError,fn,bad,**{key:minimum})
            for bad in (D("NaN"),D("sNaN"),D("Infinity"),D("-Infinity")):
                raises(fn.__name__+" rate "+repr(bad),ValueError,fn,bad,**{key:minimum})
            raises(fn.__name__+" positional count",TypeError,fn,D(".05"),2)
            if fn != r.periodic_rate_from_nominal:
                for bad in (D("-1"),D("-1.01")):
                    raises(fn.__name__+" domain "+repr(bad),ValueError,fn,bad,**{key:minimum})
            else:
                for bad in (D("-12"),D("-12.01")):
                    raises("nominal exact cutoff "+repr(bad),ValueError,fn,bad,periods_per_year=12)
        for bad,kind,n in [("144",TypeError,2),(D("144"),ValueError,1001),(D("144"),TypeError,True)]:
            raises("project answer 16 "+repr(bad)+" "+repr(n),kind,project.present_value,bad,periodic_rate=D(".2"),periods=n)
        raises("project answer 16 NaN zero horizon",ValueError,project.present_value,D("144"),periodic_rate=D("NaN"),periods=0)
        # Section 3.9 short 3: negative rate, fixed amount and horizon.
        check("negative rate PV direction",p.present_value(D("1000"),periodic_rate=D("-.2"),periods=1)==D("1250") > p.present_value(D("1000"),periodic_rate=D("-.1"),periods=1)>D("1000"))
        check("positive rate discount direction",r.discount_factor(D(".1"),periods=2)<r.discount_factor(D(".05"),periods=2)<1)
        # Supplemental incorrect inverse pair: deliberately uses 1+2*r.
        def wrong_fv(a, rate, n): return a*(1+2*rate)**n
        def wrong_pv(a, rate, n): return a/(1+2*rate)**n
        wrong=wrong_fv(D("1000"),D(".05"),2)
        check("supplemental wrong inverse passes round trip",wrong_pv(wrong,D(".05"),2)==D("1000"))
        check("supplemental independent known value detects wrong inverse",wrong==D("1210") and wrong!=D("1102.50"))
        number=D("2.345")
        check("supplemental format vs quantize", format(number,".2f")=="2.34" and number*2==D("4.690") and number.quantize(D(".01"))*2==D("4.68"))
        check("supplemental annual vs repeated monthly", (1+F("0.12"))**12 != 1+F("0.12") and (1+F("0.01"))**12!=1+F("0.12"))
        old=snapshot(ctx)
        with localcontext(Context(prec=3,Emin=-2,Emax=2)) as narrow:
            for signal in narrow.traps: narrow.traps[signal]=False
            for fn in (p.future_value,p.present_value):
                raises(fn.__name__+" zeroed factor",ArithmeticError,fn,D("1"),periodic_rate=D("-.99999"),periods=2)
                raises(fn.__name__+" overflow factor",ArithmeticError,fn,D("1"),periodic_rate=D("9"),periods=3)
            raises("FV overflow result",ArithmeticError,p.future_value,D("900"),periodic_rate=D("1"),periods=2)
            raises("PV overflow result",ArithmeticError,p.present_value,D("900"),periodic_rate=D("-.9"),periods=1)
            # Positive final values may round to finite zero by explicit 3.9 policy.
            narrow.clear_flags()
            check("documented FV finite zero and Underflow flag",p.future_value(D(".0001"),periodic_rate=D("-.9"),periods=1)==0 and narrow.flags[Underflow])
            narrow.clear_flags()
            check("documented PV finite zero and Underflow flag",p.present_value(D(".0001"),periodic_rate=D("9"),periods=1)==0 and narrow.flags[Underflow])
            for fn in (r.accumulation_factor,r.discount_factor):
                raises(fn.__name__+" rounded-zero factor",ArithmeticError,fn,D("-.99999"),periods=2)
                raises(fn.__name__+" overflow factor",ArithmeticError,fn,D("9"),periods=3)
            raises("reciprocal overflow",ArithmeticError,r.discount_factor,D("-.99"),periods=2)
            raises("annual rounded -1",ArithmeticError,r.effective_annual_rate,D("-.9"),periods_per_year=4)
            raises("rounded periodic -1",ArithmeticError,r.periodic_rate_from_nominal,D("-11.999"),periods_per_year=12)
            check("nominal tiny rate rounds to zero",r.periodic_rate_from_nominal(D(".0001"),periods_per_year=366)==0)
            check("annual cancellation documented",r.effective_annual_rate(D(".0001"),periods_per_year=1)==0)
            check("strict mathematical direction may round equal",r.discount_factor(D(".0001"),periods=1)==r.discount_factor(D(".0002"),periods=1)==1)
            direct=p.present_value(D("7"),periodic_rate=D(".03"),periods=2)
            staged=D("7")*r.discount_factor(D(".03"),periods=2)
            print("LOW PRECISION direct/staged",direct,staged)
            # Find an ordinary finite counterexample under this context, with exact independent rational oracle.
            pairs=[]
            for val in range(1,30):
                a=D(val); d=p.present_value(a,periodic_rate=D(".03"),periods=2)
                s=a*r.discount_factor(D(".03"),periods=2)
                if d!=s: pairs.append((val,str(d),str(s)))
            check("low precision direct vs staged differs",bool(pairs))
            check("published illustrative low precision outputs", (8,"7.55","7.54") in pairs and r.accumulation_factor(D(".03"),periods=2)==D("1.06") and r.discount_factor(D(".03"),periods=2)==D(".943"))
            check("supplemental exact rational for low precision example",F(8)/(1+F(".03"))**2==F(80000,10609))
            print("LOW PRECISION differing pairs",pairs[:5])
            narrow.traps[Overflow]=True
            raises("trapped overflow propagates",Overflow,p.future_value,D("900"),periodic_rate=D("1"),periods=2)
        check("local context restores full caller state",snapshot(ctx)==old)
        ctx.clear_flags()
        settings=snapshot(ctx)[:-1]
        p.present_value(D("1"),periodic_rate=D(".03"),periods=1)
        check("active context flags may change; settings preserved",ctx.flags[Inexact] and snapshot(ctx)[:-1]==settings)
        with localcontext(Context(prec=3)) as low:
            low.traps[Inexact]=True
            prior=snapshot(low)
            check("project independently fixed precision", project.effective_annual_rate(D(".01"),periods_per_year=12)==D(".126825030131969720661201"))
            check("project caller state preserved",snapshot(low)==prior)
print(f"SUMMARY {total-failed}/{total} predicates passed; {failed} failed")
sys.exit(bool(failed))
