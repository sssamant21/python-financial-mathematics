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
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.03-parameters-and-arguments.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-03/3.02-graphs-and-financial-interpretation.md"


def blocks(path):
    fence = chr(96)*3
    return re.findall(fence+'python\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
ns = {}
examples = blocks(first)
assert len(examples) == 22
for i, code in enumerate(examples, 1):
    if i == 15:
        try:
            exec(code, {"future_value": ns["future_value"], "Decimal": D})
        except TypeError as exc:
            assert "multiple values" in str(exc) and "present_value" in str(exc)
        else:
            raise AssertionError("Expected duplicate argument error")
        continue
    out = io.StringIO()
    with redirect_stdout(out):
        exec(code, ns)
    if i == 2:
        assert out.getvalue().strip() == "16,288.95"
    if i == 5:
        shown = {}
        text = first.read_text(encoding='utf-8').split("## 3.3.6 Argument Binding")[1]
        exec(text.split(chr(96)*3+'text')[1].split(chr(96)*3)[0], {"Decimal": D}, shown)
        assert shown == dict(present_value=D("12500"), periodic_rate=D("0.05"), periods=10)
        assert ns["combined_value"] == ns["future_value"](**shown) == 12500*F(21,20)**10
    if i in (4,8,10,12,14):
        assert eval(code[code.index("future_value("):], ns) == ns["amount"] == 10000*F(21,20)**10
    if i == 11:
        assert f'{ns["value"]:,.2f}' == '8,638.38'
    if i == 18:
        assert out.getvalue().strip() == '10000'
    if i == 19:
        assert ns["payments"] == [D(100),D(25)]
for args in [(D(1),D(".05")), (D(1),D(".05"),1,2)]:
    try:
        ns["future_value"](*args)
    except TypeError:
        pass
    else:
        raise AssertionError(args)
assert ns["calculate_net_cash_flow"](D(500),D(200)) == 300
assert ns["calculate_net_cash_flow"](D(500),D(-200)) == 700
assert ns["next_balance"](D(1000), D(".05"), D(100)) == 1150
assert ns["future_value"](D(1100),D(".05"),1) == 1155
assert ns["present_value"](D(100),D(".05"),0) == 100
assert ns["target_reached"](D(1),D(1))
print("PASS Book 1: 21 sequential blocks, isolated duplicate binding, displayed bindings, cash flows and timing",flush=True)
folder = second.parent / "code"
sys.path.insert(0,str(folder))
for script in ("section_3_02.py","check_section_3_02.py"):
    subprocess.run([sys.executable,"-B",script],cwd=folder,check=True)
lab, = blocks(second)
exec(lab,{})
from section_3_02 import coordinates, break_even
rows = coordinates(25,15,40,6)
table = second.read_text(encoding="utf-8").split("| Quantity | Revenue | Total cost | Profit |")[1]
values = tuple(tuple(map(int,line.strip('|').split('|'))) for line in table.splitlines()[2:9])
assert values == rows
svg = second.with_name("graph-3-02.svg").read_text(encoding="utf-8")
for q,r,c,p in values:
    assert (r,c,p) == (25*q,40+15*q,10*q-40)
    x = 100+100*q
    assert f'<circle cx="{x}" cy="{380-1.7*r:.1f}"' in svg
    assert f'<rect x="{x-5}" y="{375-1.7*c:.1f}"' in svg
    assert f'<path d="M{x} {372-1.7*p:.1f} l8 8 -8 8 -8 -8Z"' in svg
assert break_even(5,10,40) == ("outside_domain",-8)
assert break_even(20,20,50) == ("none",None)
assert break_even(20,20,0) == ("all",None)
print("PASS Book 2: inline assertions, seven table rows, 21 SVG markers and boundary cases")
