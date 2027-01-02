"""Run with Python 3.12 and mypy 2.5.0 in a trusted checkout."""
import decimal
import re
import subprocess
import sys
from decimal import Decimal as D
import math
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[5]
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.14-chapter-project-financial-mathematics-function-library.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-04/4.03-logarithm-rules-and-their-domains.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
lab,tests,demo = blocks(first)
expected, = blocks(first,"text")
example, = blocks(second)
folder = second.parent / "code"
with TemporaryDirectory() as tmp:
    def write(name, content):
        (Path(tmp)/name).write_text(content, encoding="utf-8")

    def run(*args, success=True):
        result = subprocess.run([sys.executable, "-B", *args], cwd=tmp, text=True, capture_output=True)
        assert (result.returncode == 0) == success, (args, result.stdout, result.stderr)
        return (result.stdout+result.stderr).strip()

    files=["financial_functions.py","test_function_library.py","demo_function_library.py","example43.py"]
    for name,content in zip(files,(lab,tests,demo,example)):
        write(name,content)
    modules = ["section_4_03.py","check_section_4_03.py"]
    for name in modules:
        write(name,(folder/name).read_text(encoding="utf-8"))
    suite = ("-m","unittest","-v","test_function_library")
    names = re.findall(r"def (test_\w+)\(",tests)
    assert len(names)==12
    for opts in [(),("-O",),("-OO",)]:
        log = run(*opts,*suite)
        assert "Ran 12 tests" in log and log.endswith("OK")
    for name in names:
        log = run(*suite[:-1],suite[-1]+".TestFunctionLibrary."+name)
        assert "Ran 1 test" in log and log.endswith("OK")
    assert not run("-c","import financial_functions, demo_function_library")
    assert run(files[2])==expected.strip()
    print(expected)
    print("PASS: 12 methods individually and together, full suite under -O and -OO, silent imports and exact output")
    for old,new,test,reason in [
        ("future_amount / growth","future_amount * growth","test_known_valuations","146.41"),
        ("and discount == 1:","and discount == 0:","test_factors","ArithmeticError not raised")]:
        assert lab.count(old)==1
        write(files[0],lab.replace(old,new))
        log=run(*suite,success=False)
        failures=re.findall(r"^FAIL: (test_\w+)",log,re.M)
        assert "ERROR:" not in log and test in failures and reason in log, log
        print("Detected",new,"in",sorted(set(failures)))
    write(files[0],lab)
    assert run(*suite).endswith("OK")
    print("PASS: restored suite")
    run(files[3])
    for name in modules:
        print(run(name))
    for flag in ("-O","-OO"):
        assert "Assertions required" in run(flag,modules[1],success=False)
    print(run("-m","mypy","--strict","--cache-dir=/dev/null",*files,*modules))

ns={"__name__":"review"}
exec(lab,ns)
for p in (-50,-10,0,1,5,25):
    rate=D(p)/100
    for n in (0,1,2,12,17,1000):
        exact=F(100+p,100)**n
        for name,ref in [("accumulation_factor",exact),("discount_factor",1/exact)]:
            assert abs(F(ns[name](rate,periods=n))/ref-1) < F(1,10**38)
        for name,ref in [("future_value",1000*exact),("present_value",1000/exact)]:
            assert abs(F(ns[name](D(1000),periodic_rate=rate,periods=n))/ref-1)<F(1,10**38)
        for m in (1,4,12,366):
            nominal=rate*m
            assert ns["periodic_rate_from_nominal"](nominal,periods_per_year=m)==rate
            assert abs(F(ns["present_value_from_nominal"](D(1000),nominal_annual_rate=nominal,periods_per_year=m,periods=n))/(1000/exact)-1)<F(1,10**38)
    for m in (1,4,12,366):
        if p==-50 and m==366:
            # The exact rate is -1 + 2**-366. At 40 digits it rounds to -1.
            assert F(1,2**366) < F(1,2*10**40)
            try:
                ns["effective_annual_rate"](rate,periods_per_year=m)
            except ArithmeticError as exc:
                assert "effective annual rate is unusable" in str(exc)
            else:
                raise AssertionError("Expected rejection of a rate rounded to -1")
            print("PASS: rejected annual rate rounded to -1")
            continue
        actual=ns["effective_annual_rate"](rate,periods_per_year=m)
        assert abs(F(actual)+1-F(100+p,100)**m) < F(1,10**38)*max(1,F(100+p,100)**m)
try:
    ns["accumulation_factor"](D("-0."+"9"*1001),periods=1000)
except ArithmeticError:
    pass
else:
    raise AssertionError("Expected rejection of a zero factor")
print("PASS: rational benchmarks for seven functions, 36 rate and horizon pairs, four compounding frequencies and growth underflow")
sys.path.insert(0,str(folder))
from section_4_03 import log_power,log_return,cumulative_log_return,simple_return_from_log
with decimal.localcontext() as ctx:
    ctx.prec=100
    for a,b,s in [(100,110,"0.09531018"),(110,105,"-0.04652002"),(100,105,"0.04879016"),(200,231,"0.14410034")]:
        ref=(D(b)/a).ln()
        assert ref.quantize(D("1e-8"))==D(s)
        assert math.isclose(log_return(a,b),float(ref),rel_tol=1e-12)
    assert (-16*D(10).ln()).quantize(D("1e-5"))==D("-36.84136")
    for x in range(-100,101):
        assert (x!=-2 and F(x-5,x+2)>0)==(x < -2 or x > 5)
        if x:
            assert math.isclose(log_power(abs(x),2),math.log(x*x),rel_tol=1e-12)
    assert math.isclose(simple_return_from_log(cumulative_log_return([100,110,105])),0.05,rel_tol=1e-12)
print("PASS: 201 domain cases, 200 log-square cases and printed log returns")
