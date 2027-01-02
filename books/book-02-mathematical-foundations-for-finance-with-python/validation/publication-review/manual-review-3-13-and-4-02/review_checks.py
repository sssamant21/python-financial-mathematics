"""Run with Python 3.12 and mypy 2.5.0 in a trusted checkout."""
import decimal
import re
import subprocess
import sys
from decimal import Decimal as D
import math
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[5]
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.13-testing-financial-functions.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-04/4.02-natural-exponential-and-logarithm.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
prereq = first.with_name("3.12-pure-functions-and-reproducibility.md")
lab = blocks(prereq)[-1]
tests, = blocks(first)
example, = blocks(second)
folder = second.parent / "code"
with TemporaryDirectory() as tmp:
    def write(name, content):
        (Path(tmp)/name).write_text(content, encoding="utf-8")

    def run(*args, success=True):
        result = subprocess.run([sys.executable, "-B", *args], cwd=tmp, text=True, capture_output=True)
        assert (result.returncode == 0) == success, (args, result.stdout, result.stderr)
        return (result.stdout+result.stderr).strip()

    write("reproducibility_lab.py",lab)
    write("test_financial_functions.py",tests)
    write("example.py",example)
    modules = ["section_4_02.py","check_section_4_02.py"]
    for name in modules:
        write(name,(folder/name).read_text(encoding="utf-8"))
    suite = ("-m","unittest","-v","test_financial_functions")
    names = re.findall(r"def (test_\w+)\(",tests)
    assert len(names)==12
    for opts in [(),("-O",),("-OO",)]:
        log = run(*opts,*suite)
        assert "Ran 12 tests" in log and log.endswith("OK")
    for name in names:
        log = run(*suite[:-1],suite[-1]+".TestPresentValue."+name)
        assert "Ran 1 test" in log and log.endswith("OK")
    print("PASS: twelve methods individually and as a suite under normal execution, full suite under -O and -OO")
    for old,new in [("future_amount / growth","future_amount * growth"),
                    ("** periods","** (periods + 1)")]:
        assert lab.count(old)==1
        write("reproducibility_lab.py",lab.replace(old,new))
        log = run(*suite,success=False)
        failures = re.findall(r"^FAIL: (test_\w+)",log,re.M)
        assert "ERROR:" not in log and failures.count("test_known_values")==3
        if "*" in new and "growth" in new:
            assert "156.25" in log
        print("Detected",new,"in",sorted(set(failures)))
    write("reproducibility_lab.py",lab)
    assert run(*suite).endswith("OK")
    print("PASS: restored suite")
    run("example.py")
    for name in modules:
        print(run(name))
    for flag in ("-O","-OO"):
        assert "Assertions required" in run(flag,modules[1],success=False)
    print(run("-m","mypy","--strict","reproducibility_lab.py","test_financial_functions.py","example.py",*modules))

ns={"__name__":"review"}
exec(lab,ns)
pv = ns["fixed_present_value"]
with decimal.localcontext() as ctx:
    ctx.prec=80
    err = abs(pv(D(100),periodic_rate=D(2),periods=1)-D(100)/3)
    assert err < D("5e-39")
    print("Absolute error against 80-digit 100/3:",err)
    assert pv(D(144),periodic_rate=D(".20"),periods=2)==100
    assert pv(D(1),periodic_rate=D("-.99"),periods=1)==100
    assert (D(2).ln()/D(".06")).quantize(D(".00001"))==D("11.55245")
    assert (D("1.21").ln()/2).quantize(D(".00000001"))==D(".09531018")
    assert (D(1000)*D("-.15").exp()).quantize(D(".00001"))==D("860.70798")
    assert (D(2).ln()/10).quantize(D(".0000001"))==D(".0693147")
    assert (D(500)*D("-.12").exp()).quantize(D(".0001"))==D("443.4602")
    assert abs(D("1.05").ln().exp()-1-D(".05")) < D("1e-75")
    assert (600*D(10).ln()).quantize(D(".0001")) == D("1381.5511")
    assert (D("1e300")*D(-800).exp()).quantize(D("1e-52")) == D("3.6679e-48")
    sys.path.insert(0,str(folder))
    from section_4_02 import continuous_value,continuous_present_value,continuous_rate,time_to_target
    for amount in (1e-80,0.01,100,1e80):
        for r in (-.25,-.03,.01,.06,.15):
            for t in (.25,1,3,10):
                final = float(D(amount)*(D(r)*D(t)).exp())
                present = float(D(amount)*(-D(r)*D(t)).exp())
                for actual, reference in [
                    (continuous_value(amount,r,t),final),
                    (continuous_present_value(amount,r,t),present),
                    (continuous_rate(amount,final,t),float((D(final)/D(amount)).ln()/D(t))),
                    (time_to_target(amount,final,r),float((D(final)/D(amount)).ln()/D(r)))]:
                    assert math.isclose(actual,reference,rel_tol=1e-12,abs_tol=0)
print("PASS: exercise calculations, printed precision and 320 comparisons with 80-digit Decimal references")
