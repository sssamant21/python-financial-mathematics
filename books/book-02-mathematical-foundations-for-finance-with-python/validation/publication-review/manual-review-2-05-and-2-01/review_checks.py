"""Run with assertions enabled from a checkout of the reviewed revision."""
from contextlib import redirect_stdout
from decimal import Decimal as D, ROUND_HALF_UP
from fractions import Fraction as Q
from io import StringIO
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Run without -O")
root = Path(__file__).resolve().parents[5]
first = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.05-for-loops.md").read_text(encoding="utf-8")
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-02/2.01-algebraic-expressions-and-equivalent-forms.md"
lesson = second.read_text(encoding="utf-8")
pattern = r"```python\n(.*?)\n```"
blocks = re.findall(pattern, first, re.S)


def run(code):
    with redirect_stdout(StringIO()) as out:
        exec(code, {})
    return out.getvalue().strip()


fees = "15.00000\n37.50000\n60.00000"
expected = [
    "1\n2\n3", "3", "100.00\n150.00\n200.00",
    "Current cash flow: 100.00\nCurrent cash flow: 150.00\nCurrent cash flow: 200.00",
    "Cash flow:\n100.00\nCash flow:\n150.00\nCash flow:\n200.00\nProcessing complete.",
    "0.015", fees, "Below target\nTarget achieved\nTarget achieved", "0.07\n0.12", "450.00",
    "2", "positive_total = 1150.00\nnegative_total = -1000.00",
    "[Decimal('15.00000'), Decimal('37.50000'), Decimal('60.00000')]", "0.00",
    "[Decimal('1000.00'), Decimal('2500.00'), Decimal('4000.00')]", fees, "37.50000",
    "0.03 Below Target\n0.05 Target\n0.08 Target\n0.12 High\n0.16 Exceptional"
]
for i, (block, answer) in enumerate(zip(blocks, expected, strict=True), 1):
    assert run(block) == answer, i
for values, total in [("[]","0.00"),("[Decimal('100')]","100.00"),
                      ("[Decimal('-1'), Decimal('0'), Decimal('1')]","0.00")]:
    assert run(re.sub(r"cash_flows = \[.*?\]", "cash_flows = " + values, blocks[9], flags=re.S)) == total
for rate, label in [("0.0499","Below Target"),("0.05","Target"),("0.0999","Target"),
                    ("0.10","High"),("0.1499","High"),("0.15","Exceptional")]:
    assert run(blocks[-1].replace("0.03", rate, 1)).splitlines()[0] == rate + " " + label
fee = D("0.005")
assert 2 * fee.quantize(D("0.01"), rounding=ROUND_HALF_UP) == D("0.02")
assert (2 * fee).quantize(D("0.01"), rounding=ROUND_HALF_UP) == D("0.01")
print("PASS: 18 isolated examples, three accumulation cases, six threshold cases and both rounding orders")
code = second.parent / "code"
lab = code / "section_2_01.py"
assert re.findall(pattern, lesson, re.S) == [lab.read_text(encoding="utf-8").rstrip()]
actual = subprocess.check_output([sys.executable, "-B", lab], text=True)
assert "```text\n" + actual + "```" in lesson
print(actual, end="")
p, r, fixed, k = 800, Q(1,20), 4, Q(1,100)
assert 3*p*(1+r)-2*p-fixed == p*(1+3*r)-fixed
gross = p*(1+r)
initial_fee_value = gross-fixed-k*p
ending_fee_value = gross-fixed-k*gross
assert initial_fee_value == 828 and (initial_fee_value-p)/p == Q(7,200)
assert ending_fee_value == Q("827.60") and (ending_fee_value-p)/p == Q(69,2000)
assert (ending_fee_value-initial_fee_value)/p == -r*k == Q(-5,10000)
a,b = Q("0.02"), Q("0.03")
assert (1+a)*(1+b) == Q("1.0506") and a*b == Q("0.0006")
assert Q(4**2-9,4-3) == 7 and 3-3 == 0
assert (100*Q("0.10")-5)/100 == Q("0.05") and Q("0.10")-5 == Q("-4.9")
print("PASS: lab source, expected output and numerical checks for all six answers", flush=True)
subprocess.run([sys.executable, "-B", code / "check_section_2_01.py"], check=True)
