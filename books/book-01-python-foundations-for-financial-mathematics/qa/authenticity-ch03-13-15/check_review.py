"""Run exact Chapter 3 testing/project/solution listings and scoped independent probes."""
from contextlib import redirect_stdout
from decimal import Context, Decimal, ROUND_DOWN, localcontext, getcontext
from fractions import Fraction
import importlib
import io
from pathlib import Path
import re
import sys
import tempfile
import unittest

root = Path(sys.argv[1])
def listings(n, solution=False):
    path = next((root / "solutions" if solution else root).glob(f"3.{n:02}-*.md"))
    return re.findall(r"(?ms)^```python[^\n]*\n(.*?)^```[ \t]*$", path.read_text())

def snapshot(c):
    return (c.prec,c.rounding,c.Emin,c.Emax,c.capitals,c.clamp,dict(c.flags),dict(c.traps))
passed = failed = 0
def check(label, ok):
    global passed, failed
    if ok: passed += 1
    else: failed += 1
    print("PASS" if ok else "FAIL", label)

def run_suite(suite, label, expected_fail=False):
    stream = io.StringIO()
    result = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
    check(label, (bool(result.failures) and not result.errors if expected_fail else result.wasSuccessful())
          and not result.skipped)
    if expected_fail or not result.wasSuccessful():
        print(stream.getvalue())
    return result

def raises(exception, fn):
    try: fn()
    except exception: return True
    except Exception: return False
    return False

def import_listing(name, source):
    mod = type(sys)(name)
    sys.modules[name] = mod
    out = io.StringIO()
    with redirect_stdout(out): exec(compile(source, name+".py", "exec"),mod.__dict__)
    check("silent import "+name, out.getvalue()=="")
    return mod

def hostile():
    c = Context(prec=3,rounding=ROUND_DOWN,Emin=-2,Emax=2,capitals=0,clamp=1)
    for signal in c.traps: c.traps[signal]=True
    for signal in c.flags: c.flags[signal]=True
    return c

repro_src = listings(12)[1]
test_src = listings(13)[0]
finance_src, project_src, demo_src = listings(14)
answer_src = listings(15,True)[0]
repro = import_listing("reproducibility_lab",repro_src)
tests = import_listing("test_financial_functions",test_src)
finance = import_listing("financial_functions",finance_src)
project = import_listing("test_function_library",project_src)
demo = import_listing("demo_function_library",demo_src)
answers = import_listing("chapter03_solutions",answer_src)
classes = (tests.TestPresentValue,project.TestFunctionLibrary,answers.TestChapter03Solutions)
loader = unittest.TestLoader()
for cls in classes:
    run_suite(loader.loadTestsFromTestCase(cls), cls.__name__+" normal")
    for name in loader.getTestCaseNames(cls):
        run_suite(cls(name), cls.__name__+"."+name+" alone")
    with localcontext(hostile()) as c:
        before=snapshot(c)
        run_suite(loader.loadTestsFromTestCase(cls),cls.__name__+" hostile")
        check(cls.__name__+" hostile caller unchanged", getcontext() is c and snapshot(c)==before)

expected = ("Monthly effective rate: 1.00%\nEffective annual rate: 12.682503%\n"
            "Future value: 1126.83\nRecovered present value: 1000.00\n")
for label, policy in (("ordinary", Context()), ("hostile",hostile())):
    with localcontext(policy) as c:
        before=snapshot(c)
        out=io.StringIO()
        with redirect_stdout(out): demo.main()
        check("demo "+label+" output",out.getvalue()==expected)
        check("demo "+label+" state",getcontext() is c and snapshot(c)==before)
        if out.getvalue()!=expected: print(repr(out.getvalue()))

# Separate Fraction derivation: iterate exact periodic multiplication, compare
# exact Fraction representations of returned Decimals (no ambient arithmetic).
for amount, rate, n in [("144",".20",2),("125",".25",1),("900","-.10",1),
                         ("100","-.999",1),("100","2",1),("1000",".01",12),
                         ("0",".05",2),("100",".05",0),("100","0",1000),
                         ("1234.56",".037",17)]:
    a,r=Fraction(amount),Fraction(rate)
    growth=Fraction(1)
    for _ in range(n): growth*=1+r
    for name, fn, target in [
        ("fixed PV",repro.fixed_present_value,a/growth),
        ("project PV",finance.present_value,a/growth),
        ("project FV",finance.future_value,a*growth)]:
        with localcontext(hostile()) as c:
            before=snapshot(c)
            actual=fn(Decimal(amount),periodic_rate=Decimal(rate),periods=n)
            tolerance=max(abs(target),Fraction(1))*Fraction(1,10**36)
            check(f"{name} {amount} {rate} {n}", type(actual) is Decimal and abs(Fraction(actual)-target)<=tolerance)
            check(f"{name} state {amount} {rate} {n}",getcontext() is c and snapshot(c)==before)

# Nominal and annual conversion, exact integration known values and edge cases.
monthly=finance.periodic_rate_from_nominal(Decimal(".12"),periods_per_year=12)
annual=finance.effective_annual_rate(monthly,periods_per_year=12)
future=finance.future_value(Decimal("1000"),periodic_rate=monthly,periods=12)
wrapped=finance.present_value_from_nominal(future,nominal_annual_rate=Decimal(".12"),periods_per_year=12,periods=12)
growth=Fraction(101,100)**12
check("integration monthly",Fraction(monthly)==Fraction(1,100))
check("integration annual",Fraction(annual)==growth-1)
check("integration FV",Fraction(future)==1000*growth)
check("integration recovered",abs(Fraction(wrapped)-1000)<=Fraction(1,10**30))
check("zero horizon original object",finance.present_value_from_nominal(future,nominal_annual_rate=Decimal(".12"),periods_per_year=12,periods=0) is future)
check("frequency 0 rejected even at zero horizon",raises(ValueError,lambda: finance.present_value_from_nominal(future,nominal_annual_rate=Decimal(".12"),periods_per_year=0,periods=0)))
for fn in (repro.fixed_present_value,finance.present_value):
    with localcontext(hostile()) as c:
        before=snapshot(c)
        check("validation failure restored "+fn.__name__,raises(ValueError,lambda: fn(Decimal("100"),periodic_rate=Decimal("NaN"),periods=0)) and getcontext() is c and snapshot(c)==before)
        check("unusable near-minus-one growth rejected "+fn.__name__,raises(ArithmeticError,lambda: fn(Decimal("100"),periodic_rate=Decimal("-0."+("9"*1001)),periods=1000)) and getcontext() is c and snapshot(c)==before)
# Selected finite input (.01 growth) raised to horizon 1000 stays representable;
# a more extreme input cannot produce a positive representable factor under policy.
check("unusable near-minus-one factor",raises(ArithmeticError,lambda: finance.accumulation_factor(Decimal("-0."+("9"*1001)),periods=1000)))

# Mutations are temporary in-memory copies; restore the original imported module
# and function before running native final checks. No canonical code is modified.
for label, module, source, test_class, method in (
    ("3.13 multiplication",repro,repro_src,tests.TestPresentValue,"test_known_values"),
    ("3.14 multiplication",finance,finance_src,project.TestFunctionLibrary,"test_known_valuations"),
    ("answer 18 multiplication",finance,finance_src,project.TestFunctionLibrary,"test_known_valuations")):
    mutant=source.replace("result = future_amount / growth","result = future_amount * growth")
    check(label+" single replacement",mutant!=source and source.count("result = future_amount / growth")==1)
    name=module.__name__
    original=module.__dict__.copy()
    try:
        exec(compile(mutant,name+".py","exec"),module.__dict__)
        if module is repro: tests.fixed_present_value=module.fixed_present_value
        result=run_suite(test_class(method),label+" detected",True)
        check(label+" actual mismatch", any("AssertionError" in detail for _,detail in result.failures))
    finally:
        module.__dict__.clear(); module.__dict__.update(original)
        if module is repro: tests.fixed_present_value=module.fixed_present_value
    run_suite(test_class(method),label+" restored")
# Wrong horizon mutation: deliberately use one period rather than caller horizon.
original=tests.fixed_present_value
def wrong_horizon(amount, *, periodic_rate, periods):
    return original(amount,periodic_rate=periodic_rate,periods=1)
try:
    tests.fixed_present_value=wrong_horizon
    run_suite(tests.TestPresentValue("test_known_values"),"wrong horizon detected",True)
finally: tests.fixed_present_value=original
run_suite(tests.TestPresentValue("test_known_values"),"wrong horizon restored")
print(f"TOTAL {passed}/{passed+failed}, failures={failed}")
sys.exit(bool(failed))
