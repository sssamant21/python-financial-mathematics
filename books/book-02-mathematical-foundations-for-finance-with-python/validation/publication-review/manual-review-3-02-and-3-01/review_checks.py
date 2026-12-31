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
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.02-defining-and-calling-functions.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-03/3.01-inputs-outputs-domain-and-range.md"


def blocks(path):
    fence = chr(96)*3
    return re.findall(fence+'python\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
ns = {}
examples = blocks(first)
assert len(examples) == 24
for i, code in enumerate(examples, 1):
    if i == 13:
        try:
            exec(code, {})
        except NameError as error:
            assert error.name == "show_balance"
        else:
            raise AssertionError("Expected NameError in isolated block 13")
        continue
    out = io.StringIO()
    with redirect_stdout(out):
        exec(code, ns)
    if i == 23:
        assert str(ns["result"]) == "16288.94626777441406250000"
    if i == 10:
        assert ns["result"] is ns["future_value"]
    if i == 11:
        assert ns["portfolio_value"] == 10000*F(21,20)**10+5000*F(26,25)**10
    if i in (9,12,17,18,23):
        assert out.getvalue().splitlines() == {
            9:["16,288.95"], 12:["Before call","10000","After call"],
            17:["Target reached."], 18:["100.00"], 23:["$16,288.95"]}[i]
assert ns["target_reached"](D(10), D(10))
assert not ns["target_reached"](D(9), D(10))
for n in (2, 4):
    try:
        ns["future_value"](*([D(1)]*n))
    except TypeError:
        pass
    else:
        raise AssertionError(n)
for x, label in [(-1,"negative"),(0,"zero"),(1,"positive")]:
    assert ns["classify_cash_flow"](D(x)) == label
for x in ("NaN","Infinity","-Infinity"):
    try:
        ns["classify_cash_flow"](D(x))
    except ValueError:
        pass
    else:
        raise AssertionError(x)
assert ns["total_cash_flows"]([]) == 0
assert ns["simple_interest_value"](D(1000),D(".05"),2) == 1100
assert ns["future_value"](D(1000),D(".05"),2) == D("1102.50")
assert ns["future_value"](D(100),D(".01"),2) == D("102.01")
print("PASS Book 1: 23 sequential blocks and isolated NameError, binding, cash flows, targets and calculations", flush=True)
folder = second.parent / "code"
sys.path.insert(0,str(folder))
for script in ("section_3_01.py","check_section_3_01.py"):
    subprocess.run([sys.executable,"-B",script],cwd=folder,check=True)
lab, = blocks(second)
exec(lab,{})
from section_3_01 import profit, discounted_value, attainable_profits
assert profit("5/6",price=20,unit_cost=8,fixed_cost=60,whole_units=False) == -50
assert discounted_value(100,1) == 50
assert attainable_profits(price=12,unit_cost=8,fixed_cost=100,capacity=24)[-1] == -4
assert profit(25,price=12,unit_cost=8,fixed_cost=100) == 0
for y in [F(-8), F(-1,7), F(1,9), F(9)]:
    c = 110 if y > 0 else -110
    assert discounted_value(c,F(c)/y-1) == y
    x = 4+1/y
    assert 1/(x-4) == y
print("PASS Book 2: inline example, fractional quantity, capacity, break-even and inverse checks")
