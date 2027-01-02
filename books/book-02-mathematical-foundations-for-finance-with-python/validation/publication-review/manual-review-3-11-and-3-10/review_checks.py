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
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.11-function-composition.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-03/3.10-exercises-and-applied-problems.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
nested, staged, fees, lab = blocks(first)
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

    write("composition_lab.py", lab)
    write("rates.py", nested+"\n"+staged)
    write("fees.py", fees)
    write("example.py", example)
    modules = [f"section_3_0{i}.py" for i in range(1,10)] + ["check_section_3_09.py","check_section_3_10.py"]
    for name in modules + ["check_exact_domain_boundaries.py"]:
        write(name, (folder/name).read_text(encoding="utf-8"))
    assert run("composition_lab.py") == expected.strip()
    print(expected)
    assert "4 passed" in run("-m","doctest","-v","composition_lab.py")
    assert not run("-c","import composition_lab as m; m.run_checks()")
    for opt in ("-O","-OO"):
        for file in ("composition_lab.py","check_section_3_10.py"):
            assert "PASS" not in run(opt,file,success=False)
    for file in ("rates.py","fees.py","example.py"):
        run(file)
    print("PASS: all examples, imports, four doctests, validation order, zero-period identity and optimization guards")
    for file in modules[-2:]:
        print(run(file))
    run("check_exact_domain_boundaries.py")
    print("PASS: exact domain boundaries")
    print(run("-m","mypy","--strict","composition_lab.py","rates.py","fees.py","example.py",*modules))

ns = {"__name__":"example"}
exec(lab,ns)
pv = ns["present_value_from_nominal"]
for pct in (-10,0,5,8,12,25):
    for m in (1,2,4,12,365,366):
        for n in (0,1,2,12,24,1000):
            exact = F(101)/(1+F(pct,100*m))**n
            actual = pv(D(101),nominal_annual_rate=D(pct)/100,periods_per_year=m,periods=n)
            assert abs(F(actual)/exact-1) < F(1,10**23)
assert abs(pv(D("1082.43216"),nominal_annual_rate=D(".08"),periods_per_year=4,periods=4)-1000)<D("1e-20")
assert (D(101)/D("1.12")).quantize(D(".01"))==D("90.18")
assert D(".014").quantize(D(".01"))*3 == D(".03")
assert (D(".014")*3).quantize(D(".01")) == D(".04")
for a,m,n,error in [(D("Infinity"),12,1,ValueError),(D(100),D("1.5"),1,TypeError),(D(100),12,-1,ValueError)]:
    try:
        pv(a,nominal_annual_rate=D(".12"),periods_per_year=m,periods=n)
    except error:
        pass
    else:
        raise AssertionError((a,m,n))
with decimal.localcontext() as ctx:
    ctx.prec = 3
    try:
        pv(D(100),nominal_annual_rate=D("-11.999"),periods_per_year=12,periods=0)
    except ArithmeticError:
        pass
    else:
        raise AssertionError("Rate should round to -1")
print("PASS: 216 exact rational benchmarks within relative tolerance 1e-23, quarterly example, rounding and rejection cases")

source = second.read_text(encoding="utf-8")
questions = source.split("## 3.10.2")[0]
points = [int(x) for x in re.findall(r"\((\d+)\)$",questions,re.M)]
assert points == [5]*5+[6]*5+[5]*4+[20,5] and sum(points)==100
assert [12*q-30 for q in range(6)] == [-30,-18,-6,6,18,30]
assert F(2*10+5,2)==F(25,2) and 2*F(10,2)+5==15
assert F(24+40,8)==8 and F(20+40,8)==F(15,2)
assert (-2)**2 == 2**2 == 4 and F(1,2*4)==F(1,8)
assert [F(min(a,100)+3*max(0,a-100),100) for a in (100,150)]==[1,F(5,2)]
assert [q*(15 if q<10 else 12) for q in (9,10,11)]==[135,120,132]
assert [10*q-(50 if q<=5 else 90) for q in (5,6,9)]==[0,-30,0]
assert [7*n-21 for n in range(9)]==list(range(-21,36,7))
assert max((14*q-(q*q+4*q+20),q) for q in range(11))==(5,5)
assert 110/(1+F(1,10))==100
assert [50 if q<=5 else 90 for q in (0,4,5,6)]==[50,50,50,90]
def differences(xs):
    return [b-a for a,b in zip(xs,xs[1:])]
diff = differences([3,6,11,18,27])
assert diff==[3,5,7,9] and differences(diff)==[2,2,2]
assert F(0.1)!=F("0.1")
for revised, header, start in [(False,"| q | Revenue | Cost | Profit |",0),
                               (True,"| Items | Revised revenue | Total cost | Revised profit |",4)]:
    rows = source.split(header)[1].splitlines()[2:11-start]
    gains = []
    for q in range(9):
        revenue = (23 if revised and q>=7 else 25)*q
        cost = (70 if q>=6 else 40)+15*q
        gains.append(revenue-cost)
        if q>=start:
            assert list(map(int,rows[q-start].strip("|").split("|"))) == [q,revenue,cost,gains[-1]]
    assert [q for q,x in enumerate(gains) if x==0] == ([4] if revised else [4,7])
    assert max(gains)==10 and [q for q,x in enumerate(gains) if x==10] == ([5] if revised else [5,8])
print("PASS: 16 questions, 100 points, arithmetic spot checks and all 14 table rows")
