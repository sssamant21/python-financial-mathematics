"""Run with Python assertions enabled from a trusted checkout."""
import io
import re
import subprocess
import sys
from contextlib import redirect_stdout
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[5]
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.04-return-values.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-03/3.03-composition-of-functions.md"


def blocks(path):
    fence = chr(96)*3
    return re.findall(fence+'python\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
ns = {}
examples = blocks(first)
assert len(examples) == 15
expected = re.findall(chr(96)*3+'text\n(.*?)\n'+chr(96)*3, first.read_text(encoding="utf-8"), re.S)
for i, code in enumerate(examples, 1):
    out = io.StringIO()
    with redirect_stdout(out):
        exec(code, ns)
    if i in (1,3,4,10,15):
        assert out.getvalue().strip() == {
            1:expected[0], 3:"250", 4:"Net cash flow: 250.00",
            10:"First target period: 0", 15:expected[-1]}[i]
for flags in ([], ["-O"], ["-OO"]):
    proc = subprocess.run([sys.executable,"-I",*flags,"-c",examples[-1]],
                          capture_output=True,text=True)
    if flags:
        assert proc.returncode and "assertions enabled" in proc.stderr and "PASS" not in proc.stdout
    else:
        assert proc.returncode == 0 and proc.stdout.strip() == expected[-1]
assert ns["investment_summary"](D(100),D(90)) == (90,-10)
for x in (1,2,3):
    assert ns["net_cash_flow"](D(x),D(2)) == x-2
for x,y in ((D("Infinity"),D(0)),(D(100),D("NaN"))):
    try:
        ns["future_value"](x,y,0)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid inputs at time zero")
for rate in (-10,0,5):
    for periods in range(11):
        result = ns["future_value"](D(1000),D(rate)/100,periods)
        assert F(result) == 1000*F(100+rate,100)**periods
print("PASS Book 1: 15 blocks, normal lab output, -O and -OO rejection, zero-horizon validation and 33 accumulation cases",flush=True)
folder = second.parent / "code"
sys.path.insert(0,str(folder))
for script in ("section_3_03.py","check_section_3_03.py"):
    subprocess.run([sys.executable,"-B",script],cwd=folder,check=True)
lab, = blocks(second)
exec(lab,{})
from section_3_03 import net_present_value, discounted_gross_minus_fee, affine, compose
later = net_present_value(220,20,F(1,10))
now = discounted_gross_minus_fee(220,20,F(1,10))
assert later == F(2000,11) and now == 180 and later-now == F(20,11)
f,g,h = affine(2,3),affine(4,5),affine(3,-1)
assert compose(f,compose(g,h))(1) == compose(compose(f,g),h)(1) == 29
for x in (F(-301,100),-3,0,3,F(301,100)):
    assert (9-x*x >= 0) == (-3 <= x <= 3)
print("PASS Book 2: inline lab, fee timing, associativity and square-root boundaries")
