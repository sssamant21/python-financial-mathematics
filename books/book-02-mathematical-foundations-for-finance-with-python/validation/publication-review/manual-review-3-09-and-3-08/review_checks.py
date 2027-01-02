"""Run with Python 3.12 and mypy 2.5.0 in a trusted checkout."""
import decimal
import re
import subprocess
import sys
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[5]
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.09-designing-present-and-future-value-functions.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-03/3.08-function-specifications-and-validation.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
lab, = blocks(first)
example, = blocks(second)
expected, = blocks(first, "text")
folder = second.parent / "code"
with TemporaryDirectory() as tmp:
    def write(name, content):
        (Path(tmp)/name).write_text(content, encoding="utf-8")

    def run(*args, success=True):
        result = subprocess.run([sys.executable, *args], cwd=tmp, text=True, capture_output=True)
        assert (result.returncode == 0) == success, (args, result.stdout, result.stderr)
        return result.stdout.strip()

    write("pv_fv_lab.py", lab)
    write("example.py", example)
    for file in folder.glob("*3_08.py"):
        write(file.name, file.read_text(encoding="utf-8"))
    assert run("pv_fv_lab.py") == expected.strip()
    print(expected)
    assert "4 passed" in run("-m","doctest","-v","pv_fv_lab.py")
    assert not run("-c","import pv_fv_lab as m; m.run_checks()")
    for opt in ("-O","-OO"):
        for file in ("pv_fv_lab.py","check_section_3_08.py"):
            assert "PASS" not in run(opt,file,success=False)
    print("PASS: import, doctests and both optimization guards")
    run("example.py")
    print(run("section_3_08.py"))
    print(run("check_section_3_08.py"))
    print(run("-m","mypy","--strict","pv_fv_lab.py","example.py","section_3_08.py","check_section_3_08.py"))

def rejects(error, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except error:
        return
    raise AssertionError((error, args, kwargs))

ns = {"__name__":"example"}
exec(lab, ns)
fv, pv = ns["future_value"], ns["present_value"]
sys.path.insert(0,str(folder))
from section_3_08 import present_value, profit

for pct in (-50,-10,0,3,5,10,25):
    r = D(pct)/100
    for n in range(11):
        factor = F(100+pct,100)**n
        assert F(fv(D(1000),periodic_rate=r,periods=n)) == 1000*factor
        discount = F(pv(D(1000),periodic_rate=r,periods=n))
        assert abs(discount*factor/1000-1) < F(1,10**26)
        if n==1:
            assert present_value(1000,F(r)) == 1000/factor
print("PASS: 77 growth and 77 discount cases against rational arithmetic, including seven one-period comparisons")
for func in (pv,fv):
    rejects(TypeError,func,D(1),D(0),2)
    rejects(TypeError,func,"1",periodic_rate=D(0),periods=2)
    rejects(TypeError,func,D(1),periodic_rate=D(0),periods=D("0.5"))
    rejects(ValueError,func,D(0),periodic_rate=D(-1),periods=0)
    rejects(ValueError,func,D(1),periodic_rate=D(0),periods=-1)
    with decimal.localcontext() as ctx:
        ctx.prec, ctx.Emin, ctx.Emax = 3,-3,3
        ctx.traps[decimal.Overflow] = True
        rejects(decimal.Overflow,func,D(1),periodic_rate=D(9),periods=4)
        ctx.traps[decimal.Overflow] = False
        rejects(ArithmeticError,func,D(1),periodic_rate=D(9),periods=4)
        rejects(ArithmeticError,func,D(1),periodic_rate=D("-0.9"),periods=6)
        assert func(D("1e-8"),periodic_rate=D(0),periods=1) == 0
        assert func(D("1e-8"),periodic_rate=D(0),periods=0) == D("1e-8")
assert fv(D(2000),periodic_rate=D(".04"),periods=3) == D("2249.728")
assert pv(D("2249.728"),periodic_rate=D(".04"),periods=3) == 2000
assert pv(D(1000),periodic_rate=D(".05"),periods=2).quantize(D(".01")) == D("907.03")
assert pv(D(100),periodic_rate=D("-.10"),periods=1) > pv(D(100),periodic_rate=D("-.05"),periods=1)
print("PASS: argument rules, context limits, final underflow, worked and exercise values")
rejects(TypeError,present_value,110,D(".10"))
rejects(TypeError,present_value,110,1/10)
assert present_value(110,"1/10")==100
terms = dict(price=25,variable_cost=15,fixed_cost=40)
for q in (-1,"1/2"):
    rejects(ValueError,profit,q,**terms)
assert [profit(q,**terms) for q in (0,1,3,"4.0")] == [-40,-30,-10,0]
print("PASS: exact inputs, losses, break-even and quantity boundaries")
