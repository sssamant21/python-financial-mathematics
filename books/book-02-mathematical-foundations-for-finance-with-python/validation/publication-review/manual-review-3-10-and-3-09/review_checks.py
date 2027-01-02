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
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.10-reusable-rate-and-discounting-functions.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-03/3.09-chapter-project-financial-function-explorer.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
lab, rounding = blocks(first)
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

    write("rate_discounting_lab.py", lab)
    write("rounding.py", rounding)
    write("example.py", example)
    modules = [f"section_3_0{i}.py" for i in range(6,10)] + ["check_section_3_09.py"]
    for name in modules:
        write(name, (folder/name).read_text(encoding="utf-8"))
    assert run("rate_discounting_lab.py") == expected.strip()
    print(expected)
    assert "6 passed" in run("-m","doctest","-v","rate_discounting_lab.py")
    assert not run("-c","import rate_discounting_lab as m; m.run_checks()")
    for opt in ("-O","-OO"):
        for file in ("rate_discounting_lab.py","check_section_3_09.py"):
            assert "PASS" not in run(opt,file,success=False)
    run("rounding.py")
    print("PASS: import, six doctests, three-digit rounding example and optimization guards")
    run("example.py")
    print(run("section_3_09.py"))
    print(run("check_section_3_09.py"))
    print(run("-m","mypy","--strict","rate_discounting_lab.py","rounding.py","example.py",*modules))

def rejects(error, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except error:
        return
    raise AssertionError((error, args, kwargs))

ns = {"__name__":"review"}
exec(lab,ns)
growth, discount = ns["accumulation_factor"], ns["discount_factor"]
convert, annual = ns["periodic_rate_from_nominal"], ns["effective_annual_rate"]
for pct in (-90,-50,-10,0,1,3,5,25):
    r = D(pct)/100
    for n in range(13):
        exact = F(100+pct,100)**n
        assert F(growth(r,periods=n)) == exact
        assert abs(F(discount(r,periods=n))*exact-1) < F(1,10**26)
        if n:
            assert F(annual(r, periods_per_year=n)) == exact-1
            assert convert(r*n,periods_per_year=n) == r
for func in (growth,discount):
    rejects(ValueError,func,D("Infinity"),periods=0)
    rejects(ValueError,func,D(0),periods=1001)
    rejects(TypeError,func,D(0),periods=True)
for func in (convert,annual):
    rejects(TypeError,func,D(0),periods_per_year=D("1.5"))
    rejects(ValueError,func,D(0),periods_per_year=367)
assert convert(D(".08"),periods_per_year=4) == D(".02")
assert annual(D(".02"),periods_per_year=4) == D(".08243216")
assert format(D("1.12")**(D(1)/12)-1,".6%") == "0.948879%"
with decimal.localcontext() as ctx:
    ctx.prec = 6
    factor = growth(D(".03"),periods=2)
    reciprocal = discount(D(".03"),periods=2)
    print("Six-digit division and multiplication:",D(8)/factor,D(8)*reciprocal)
    assert D(8)/factor == D("7.54077")
    ctx.prec = 3
    ctx.Emax = 3
    ctx.traps[decimal.Overflow] = True
    rejects(decimal.Overflow,growth,D(9),periods=4)
    ctx.traps[decimal.Overflow] = False
    rejects(ArithmeticError,growth,D(9),periods=4)
    rejects(ArithmeticError,convert,D("-11.999"),periods_per_year=12)
print("PASS: 104 growth and discount pairs, 96 nominal and annual conversion pairs, limits and exercises")
sys.path.insert(0,str(folder))
from section_3_09 import explore
source = second.read_text(encoding="utf-8")
for threshold, extra, header, count in [(None,0,"| Quantity | Revenue | Cost | Profit |",3),
                                         (5,30,"| Items | Revenue | Total cost | Profit |",5)]:
    rows = source.split(header)[1].splitlines()[2:2+count]
    report = explore(price=25,unit_cost=15,fixed_cost=40,capacity=8,
                     expansion_after=threshold,expansion_cost=extra)
    for row in rows:
        values = tuple(map(int,row.strip("|").split("|")))
        assert values == report["rows"][values[0]]
    for q, revenue, cost, profit in report["rows"]:
        assert profit == 10*q-(70 if extra and q>=6 else 40)
assert report["increments"][4:7] == (10,-20,10)
assert report["argmax"] == (5,8) and report["break_even"] == (4,7)
assert [row[-1] for row in report["rows"][5:]] == [10,-10,0,10]
print("PASS: eight printed rows and all 18 modeled profits, threshold and tied maxima")
