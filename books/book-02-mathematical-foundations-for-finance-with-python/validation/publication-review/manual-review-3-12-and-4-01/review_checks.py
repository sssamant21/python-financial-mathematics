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
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.12-pure-functions-and-reproducibility.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-04/4.01-exponential-growth-and-decay.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
ambient, lab = blocks(first)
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

    write("reproducibility_lab.py", lab)
    write("ambient.py", ambient)
    write("example.py", example)
    modules = ["section_4_01.py","check_section_4_01.py"]
    for name in modules:
        write(name, (folder/name).read_text(encoding="utf-8"))
    assert run("reproducibility_lab.py") == expected.strip()
    print(expected)
    assert "2 passed" in run("-m","doctest","-v","reproducibility_lab.py")
    assert not run("-c","import reproducibility_lab as m; m.run_checks()")
    for opt in ("-O","-OO"):
        for file in ("reproducibility_lab.py","check_section_4_01.py"):
            assert "PASS" not in run(opt,file,success=False)
    run("ambient.py")
    run("example.py")
    print("PASS: examples, imports, two doctests and optimization guards")
    for file in modules:
        print(run(file))
    print(run("-m","mypy","--strict","reproducibility_lab.py","ambient.py","example.py",*modules))

ns = {"__name__":"review"}
exec(lab,ns)
pv, snapshot = ns["fixed_present_value"], ns["context_state"]
for precision in (3,6,28,60):
    for rounding in (decimal.ROUND_UP,decimal.ROUND_DOWN,decimal.ROUND_HALF_EVEN):
        with decimal.localcontext() as ctx:
            ctx.prec,ctx.rounding = precision,rounding
            ctx.Emax,ctx.Emin = 12,-12
            ctx.clear_flags()
            ctx.flags[decimal.Clamped]=True
            ctx.traps[decimal.Inexact]=True
            ctx.traps[decimal.Overflow]=False
            before=snapshot(ctx)
            result=pv(D(1000),periodic_rate=D("0.037"),periods=17)
            assert result==D("539.2139774197578130934999783204071432070")
            assert abs(F(result)/(1000*F(1000,1037)**17)-1)<F(1,10**38)
            assert snapshot(ctx)==before and decimal.getcontext() is ctx
            for amount,rate,n,error in [
                (D(-1),D(0),1,ValueError),(D(1),D("sNaN"),0,ValueError),
                (D(1),D(0),1001,ValueError),(D(1),D(0),True,TypeError),
                (D(1),D("1e999999"),2,decimal.Overflow)]:
                try:
                    pv(amount,periodic_rate=rate,periods=n)
                except error:
                    pass
                else:
                    raise AssertionError((amount,rate,n))
                assert snapshot(ctx)==before and decimal.getcontext() is ctx
            assert pv(D("1e-1000050"),periodic_rate=D(0),periods=1)==0
            assert snapshot(ctx)==before
print("PASS: 12 caller contexts, rational valuation benchmark, 60 failure paths and final underflow")
for rounding,answer in [(decimal.ROUND_UP,D("1.3")),(decimal.ROUND_DOWN,D("1.2"))]:
    with decimal.localcontext() as ctx:
        ctx.prec,ctx.rounding=2,rounding
        assert +D("1.25")==answer
sys.path.insert(0,str(folder))
from section_4_01 import future_value, cumulative_change, linear_value, implied_rate
rows=second.read_text(encoding="utf-8").split("| Period $n$")[1].splitlines()[2:6]
assert len(rows)==4
for i,row in enumerate(rows):
    n,l,e = map(F,row.strip("|").split("|"))
    assert n==i and l==100+10*i==linear_value(100,10,i)
    assert e==100*F(11,10)**i==future_value(100,"1/10",i)
assert 1000*F(21,20)**3==F("1157.625")
assert F(21,20)**3-1==F("0.157625")
assert 500*F(4,5)**3==256 and 1-F(4,5)**3==F("0.488")
assert 200*F(11,10)**4==F("292.82")
assert 1000*F(9,10)**2==810 and F(190,1000)==F("0.19")
assert 100*F(21,20)**3-115==F("0.7625")
assert F(11,10)**2==F(121,100)
assert implied_rate(100,200,2)=={"kind":"not_rational","ratio":F(2),"periods":2}
assert (1+cumulative_change("1/100",12))**3==F(101,100)**36
print("PASS: four table rows, worked examples and exercise arithmetic")
