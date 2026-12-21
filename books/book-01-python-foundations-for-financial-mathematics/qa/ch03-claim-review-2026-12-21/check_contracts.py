"""Independent Fraction oracles and boundary predicates on extracted exact listings."""
from decimal import Decimal as D, localcontext, ROUND_DOWN, ROUND_UP, Inexact
from fractions import Fraction as F
from pathlib import Path
import re, sys, types, contextlib, io

root = Path(sys.argv[1])
modules = {}
for n, idx in {4:14,5:13,6:18,7:9,8:3,9:0,10:0,11:3,12:1,14:0,15:0}.items():
    p = next(root.rglob(f"3.{n:02}-*.md")) if n != 15 else next((root/"solutions").glob("*.md"))
    code = re.findall(r"(?ms)^(```|~~~)python[^\n]*\n(.*?)^\1\s*$", p.read_text())[idx][1]
    name = "financial_functions" if n == 14 else f"review_{n}"
    mod = types.ModuleType(name)
    sys.modules[name] = mod
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(code, str(p), "exec"), mod.__dict__)
    modules[n] = mod

checks = []
def check(label, fn, want, tol=None):
    try:
        result = fn()
        if isinstance(want, type) and issubclass(want, Exception):
            assert False, f"expected {want.__name__}, got {result!r}"
        if tol:
            with localcontext() as c:
                c.prec = 80
                c.traps[Inexact] = False
                expect = D(want.numerator)/D(want.denominator)
                assert abs(result-expect) <= max(abs(expect),D(1))*D(tol), (result, expect)
        else:
            assert result == want, (result, want)
    except Exception as e:
        ok = isinstance(want, type) and type(e) is want
        details = f"{type(e).__name__}: {e}"
    else:
        ok, details = True, repr(result)
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {label}: {details}")

class DecimalChild(D): pass
class IntChild(int): pass
class TextChild(str): pass
class HiddenNegative(D):
    def __lt__(self, other): return False

for n in (4,6,7,8,9,12,14):
    m=modules[n]
    f = m.project_balance if n==6 else m.fixed_present_value if n==12 else m.future_value
    def call(a,r,k):
        return f(a,periodic_rate=r,periods=k)
    check(f"{n} Decimal subclass",lambda:call(DecimalChild("100"),D(".05"),2),TypeError)
    check(f"{n} negative override",lambda:call(HiddenNegative("-100"),D(".05"),2),TypeError)
    check(f"{n} integer subclass",lambda:call(D("100"),D(".05"),IntChild(2)),TypeError)
    check(f"{n} rate subclass",lambda:call(D("100"),DecimalChild(".05"),2),TypeError)
    check(f"{n} invalid zero horizon",lambda:call(D("100"),D("-1"),0),ValueError)
    # 3.4 takes present_value, but accepts the same keyword rate/horizon.
    with localcontext() as c:
        c.prec=2
        check(f"{n} zero horizon exact principal",lambda:call(D("123.45"),D(".05"),0),D("123.45"))
    for raw in ("-.5","0",".05",".25"):
        for k in (1,2,5):
            g=(1+F(raw))**k
            want=F(125)/g if n==12 else F(125)*g
            check(f"{n} oracle {raw}/{k}",lambda:call(D(125),D(raw),k),want,"1e-25")
m=modules[5]
check("3.5 Decimal subclass",lambda:m.advance_balance(DecimalChild(100),D(".05")),TypeError)
check("3.5 timing subtype",lambda:m.advance_balance(D(100),D(".05"),contribution_timing=TextChild("end")),TypeError)
for timing,want in (("beginning",D("126")),("end",D("125"))):
    check("3.5 timing "+timing,lambda:m.advance_balance(D(100),D(".05"),contribution=D(20),contribution_timing=timing),want)
m=modules[7]
for obj in (iter([D(100)]),{}, "", b""):
    check("3.7 unsupported "+type(obj).__name__,lambda:m.first_target_period(obj,D(100)),TypeError)
for obj in ([D(90),D(110)],(D(90),D(110))):
    check("3.7 supported "+type(obj).__name__,lambda:m.first_target_period(obj,D(100)),1)
check("3.7 trailing invalid",lambda:m.first_target_period([D(110),D("NaN")],D(100)),ValueError)
check("3.7 scalar subclass observation",lambda:m.first_target_period([DecimalChild(110)],D(100)),TypeError)
for n in (10,11,14):
    m=modules[n]
    conv=m.periodic_rate_from_nominal
    check(f"{n} rate subtype",lambda:conv(DecimalChild(".12"),periods_per_year=12),TypeError)
    check(f"{n} frequency subtype",lambda:conv(D(".12"),periods_per_year=IntChild(12)),TypeError)
    for j,k in ((".12",12),(".08",4),("-.5",2)):
        check(f"{n} nominal {j}/{k}",lambda:conv(D(j),periods_per_year=k),F(j)/k,"1e-25")
    for r in ("-.5","0",".05",".25"):
        for k in (0,1,5):
            g=(1+F(r))**k
            check(f"{n} discount {r}/{k}",lambda:m.discount_factor(D(r),periods=k),1/g,"1e-25")
            if n!=11:
                check(f"{n} accumulation {r}/{k}",lambda:m.accumulation_factor(D(r),periods=k),g,"1e-25")
        if n!=11:
            check(f"{n} EAR {r}",lambda:m.effective_annual_rate(D(r),periods_per_year=4),(1+F(r))**4-1,"1e-25")
    if n!=14:
        with localcontext() as c:
            c.prec=1;c.rounding=ROUND_DOWN
            check(f"{n} exact cutoff valid",lambda:conv(D("-10.5"),periods_per_year=12),D("-.8"))
            c.rounding=ROUND_UP
            for raw in ("-12","-12.1"):
                check(f"{n} exact cutoff invalid {raw}",lambda:conv(D(raw),periods_per_year=12),ValueError)
    with localcontext() as c:
        c.prec=2;c.Emax=2
        huge=D("1E3") if n!=14 else D("1E1000000")
        check(f"{n} zero-horizon discount",lambda:m.discount_factor(huge,periods=0),D(1))
        if n!=11: check(f"{n} zero-horizon growth",lambda:m.accumulation_factor(huge,periods=0),D(1))
    if n in (11,14):
        check(f"{n} composition oracle",lambda:m.present_value_from_nominal(D(125),nominal_annual_rate=D(".08"),periods_per_year=4,periods=5),F(125)/(1+F(".02"))**5,"1e-25")
        with localcontext() as c:
            c.prec=2
            amt=D("123.45") if n==11 else D("123456789012345678901234567890123456789012345")
            check(f"{n} composition zero horizon",lambda:m.present_value_from_nominal(amt,nominal_annual_rate=D(".08"),periods_per_year=4,periods=0),amt)
for n in (9,14):
    m=modules[n]
    for raw in ("-.5","0",".07",".25"):
        for k in (1,2,5):
            check(f"{n} PV {raw}/{k}",lambda:m.present_value(D(125),periodic_rate=D(raw),periods=k),F(125)/(1+F(raw))**k,"1e-25")
    with localcontext() as c:
        c.prec=2
        a=D("123.45") if n==9 else D("123456789012345678901234567890123456789012345")
        check(f"{n} PV zero horizon",lambda:m.present_value(a,periodic_rate=D(".05"),periods=0),a)
check("3.15 amount subtype",lambda:modules[15].append_flow(DecimalChild(10)),TypeError)
check("3.15 new default lists",lambda:modules[15].append_flow(D(7)),[D(7)])
for n in (12,14):
    m=modules[n]; f=m.fixed_present_value if n==12 else m.present_value
    with localcontext() as c:
        c.prec=3;c.traps[Inexact]=True
        before=(c.prec,c.rounding,c.Emax,c.Emin,dict(c.traps),dict(c.flags))
        check(f"{n} fixed context oracle",lambda:f(D(125),periodic_rate=D(".07"),periods=3),F(125)/(1+F(".07"))**3,"1e-37")
        check(f"{n} caller context preserved",lambda:(c.prec,c.rounding,c.Emax,c.Emin,dict(c.traps),dict(c.flags)),before)
print(f"TOTAL {sum(checks)}/{len(checks)} passed; {len(checks)-sum(checks)} failed")
sys.exit(not all(checks))
