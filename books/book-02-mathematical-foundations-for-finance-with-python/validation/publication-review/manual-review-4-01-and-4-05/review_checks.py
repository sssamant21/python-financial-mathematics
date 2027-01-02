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
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-04/4.01-financial-data-as-structured-information.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-04/4.05-solving-for-time-and-growth-rate.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
record,collection,lab = blocks(first)
example, = blocks(second)
folder = second.parent / "code"
with TemporaryDirectory() as tmp:
    def write(name, content):
        (Path(tmp)/name).write_text(content, encoding="utf-8")

    def run(*args, success=True):
        result = subprocess.run([sys.executable, "-B", *args], cwd=tmp, text=True, capture_output=True)
        assert (result.returncode == 0) == success, (args, result.stdout, result.stderr)
        return (result.stdout+result.stderr).strip()

    files = ["records.py","structured_information_lab.py","target.py"]
    for name,content in zip(files,(record+"\n"+collection,lab,example),strict=True):
        write(name,content)
    modules = ["section_4_02.py","section_4_03.py","section_4_04.py","section_4_05.py","check_section_4_05.py"]
    for name in modules:
        write(name,(folder/name).read_text(encoding="utf-8"))
    run(files[0])
    suite = ("-m","unittest","-v","structured_information_lab")
    for opts in [(),("-O",),("-OO",)]:
        log = run(*opts,*suite)
        assert "Ran 6 tests" in log and log.endswith("OK")
        if not opts:
            print(log)
    print("PASS introductory listings and six methods normally, under -O and under -OO")
    print(run("-c", """
from decimal import Decimal, Inexact, localcontext
from structured_information_lab import sample_payment, validate_payment
from records import payments
assert [validate_payment(row) for row in payments]==payments
with localcontext() as ctx:
    ctx.prec=2
    ctx.traps[Inexact]=True
    before=repr(ctx)
    for amount in ("-1.2340","0.000","1e-1000","1e999999"):
        row=sample_payment()
        row.update(amount=Decimal(amount),payment_id="  P01  ",currency="EUR")
        result=validate_payment(row)
        assert result is not row and result==row
        assert result["amount"].as_tuple()==Decimal(amount).as_tuple()
    assert repr(ctx)==before
for field in sample_payment():
    row=sample_payment()
    del row[field]
    try:
        validate_payment(row)
    except ValueError:
        continue
    raise AssertionError(field)
print("PASS five missing fields, both sample payments, scale and whitespace preservation under restrictive precision")
"""))
    run(files[2])
    for name in modules[-2:]:
        print(run(name))
    print(run("-c", """
from fractions import Fraction as F
from section_4_05 import first_period_at_least as first
for pct in range(1,101):
    for n in range(1,7):
        start=100**n
        factor=F(100+pct,100)
        boundary=(100+pct)**n
        for diff in (-1,0,1):
            goal=boundary+diff
            k=first(start,goal,pct/100)
            assert start*factor**(k-1)<goal<=start*factor**k
assert first(10000,10609.01,.03)==3
assert 10000*F(103,100)**2==10609<F(1060901,100)<10000*F(103,100)**3
assert first(2**53,2**53+1,.01)==1
print("PASS 1800 rational threshold comparisons, one-cent target and adjacent integer inputs")
"""))
    with decimal.localcontext() as ctx:
        ctx.prec=100
        assert [format(1000*D('1.05')**n,'.2f') for n in (14,15)]==['1979.93','2078.93']
        assert format(D(2).ln()/D('1.05').ln(),'.4f')=='14.2067'
        assert format(12*(D('1.12682503013')**(D(1)/12)-1),'.14f')=='0.11999999999823'
        assert format(D('1.5').ln()/5,'.7f')=='0.0810930'
        print("PASS 100-digit check of worked values")
    print(run("-m","mypy","--version"))
    print(run("-m","mypy","--strict","--cache-dir=/dev/null",*files,*modules))
