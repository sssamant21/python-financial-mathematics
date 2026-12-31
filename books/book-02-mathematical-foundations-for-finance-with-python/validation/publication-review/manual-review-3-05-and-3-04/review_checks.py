"""Run with assertions enabled in a trusted checkout."""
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
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.05-default-and-keyword-arguments.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-03/3.04-inverse-functions.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
ns = {}
examples = blocks(first)
assert len(examples) == 14
expected, = blocks(first, "text")
with redirect_stdout(io.StringIO()) as out:
    for code in examples:
        exec(code, ns)
assert out.getvalue().strip() == expected
for flags in ([], ["-O"], ["-OO"]):
    proc = subprocess.run([sys.executable,"-I",*flags,"-c",examples[-1]],
                          capture_output=True,text=True)
    if flags:
        assert proc.returncode and "assertions enabled" in proc.stderr and "PASS" not in proc.stdout
    else:
        assert proc.returncode == 0 and proc.stdout.strip() == expected
advance = ns["advance_balance"]
for balance in (0,100,1000):
    for contribution in (0,10,100):
        for rate in (-99,-10,0,5,20):
            factor = F(100+rate,100)
            for when in ("beginning","end"):
                result = advance(D(balance),D(rate)/100,contribution=D(contribution),
                                 contribution_timing=when)
                exact = balance*factor + contribution*(factor if when == "beginning" else 1)
                assert F(result) == exact
for x,y in ((D("Infinity"),D(0)),(D(100),D("-1")),(D(100),D("-1.01"))):
    try:
        advance(x,y)
    except ValueError:
        pass
    else:
        raise AssertionError((x,y))
changed = {}
exec(examples[-1].split("def append_cash_flow")[0].replace('contribution_timing: str = "end"', 'contribution_timing: str'),changed)
try:
    changed["advance_balance"](D(100),D(0))
except TypeError as exc:
    assert "contribution_timing" in str(exc)
else:
    raise AssertionError("Timing must be required")
assert changed["advance_balance"](D(100),D(0),contribution_timing="end") == 100
print("PASS Book 1: 14 blocks, standalone output, optimized runs rejected, 90 balance cases, invalid inputs and required timing",flush=True)
folder = second.parent / "code"
sys.path.insert(0,str(folder))
for script in ("section_3_04.py","check_section_3_04.py"):
    subprocess.run([sys.executable,"-B",script],cwd=folder,check=True)
lab, = blocks(second)
exec(lab,{})
from section_3_04 import quantity_from_profit, profit, present_value, rate_from_present_value
model = dict(price=0, unit_cost=3, fixed_cost=7)
assert quantity_from_profit(-13,**model)["quantity"] == 2
assert quantity_from_profit(-6,**model)["kind"] == "outside_domain"
assert quantity_from_profit(-8,**model)["kind"] == "not_in_range"
assert quantity_from_profit(-8,whole_units=False,**model)["quantity"] == F(1,3)
for n in (18,19):
    assert profit(n,price=20,unit_cost=10,fixed_cost=100) == 10*n-100
for v in (F(1,100),50,100,200):
    r = rate_from_present_value(100,v)
    assert present_value(100,r) == v and (r>=0) == (v<=100)
print("PASS Book 2: inline example, negative margins, discrete targets and rate restrictions")
