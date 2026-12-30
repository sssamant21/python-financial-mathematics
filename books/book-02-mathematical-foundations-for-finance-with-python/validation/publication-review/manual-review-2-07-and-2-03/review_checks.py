"""Run from a source checkout with assertions enabled."""
from fractions import Fraction as Q
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Run without -O")
root = Path(__file__).resolve().parents[5]
first = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.07-iterating-across-cash-flows-and-periods.md").read_text(encoding="utf-8")
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-02/2.03-fractions-and-rational-equations.md"
lesson = second.read_text(encoding="utf-8")
pattern = r"```python\n(.*?)\n```"
blocks = re.findall(pattern, first, re.S)


def run(source):
    return subprocess.check_output([sys.executable, "-I", "-B", "-c", source],
                                   timeout=5, text=True).strip()


rows = "1000.00 200.00 1200.00\n1200.00 -50.00 1150.00\n1150.00 300.00 1450.00"
expected = [
    "100\n200\n300", "100\n200\n300", "4", "-1000.00\n250.00\n300.00\n600.00",
    "150.00", "-1000.00\n-750.00\n-450.00\n150.00",
    "Inflows: 1150.00\nOutflows: -1000.00\nNet: 150.00\nZero entries: 0",
    "(0, Decimal('-1000.00'))", "0 -1000.00 -1000.00\n1 250.00 -750.00\n2 300.00 -450.00\n3 600.00 150.00",
    "5500.00\n6000.00\n6750.00\n7750.00", "10300.0000\n10712.000000\n10497.76000000\n11022.6480000000",
    "1200.00\n1150.00\n1450.00", rows, rows, "0.00\n0.00\n0.00", "0.00"
]
for i, (block, answer) in enumerate(zip(blocks, expected, strict=True), 1):
    assert run(block) == answer, i
assert run(blocks[6].replace("cash_flows = [", "cash_flows = [Decimal('0'),")) == expected[6][:-1]+"1"
assert run(blocks[14].replace('1200.00','1200.01',1)) == "0.01\n0.00\n0.00"
assert run(blocks[14].replace("differences = []", "del trace[1]\ndifferences = []")) == "0.00\n0.00"
assert Q(103*104*98*105,100**4) - 1 == Q("0.1022648")
assert 1100*Q("1.1") - (1000*Q("1.1")+100) == 10
d = Q(10,11)
assert round(100*(d+d**3),2) == Q("166.04")
assert round(100*(d+d**2),2) == Q("173.55")
tail = 2000 - sum(100*Q(20,21)**i for i in range(1,31))
assert tail == 2000*Q(20,21)**30 and round(tail,2) == Q("462.75")
print("PASS: 16 isolated examples, zero entry, altered and missing rows, compounding, event timing and present values")

code = second.parent / "code"
lab = code / "section_2_03.py"
assert re.findall(pattern, lesson, re.S) == [lab.read_text(encoding="utf-8").rstrip()]
actual = subprocess.check_output([sys.executable, "-B", lab], text=True)
assert "```text\n" + actual + "```" in lesson
print(actual, end="")
sys.path.insert(0, str(code))
from section_2_03 import solve_ratio, principal_for_fee_target

x = 3
assert Q(1,x) + Q(2,x+3) == Q(3*x+3,x*(x+3)) == Q(2,3)
for x in (-3,0):
    assert x*(x+3) == 0
x = 8-4
assert x*x-16 == 8*(x-4) and x-4 == 0
valid = solve_ratio(a=3,b=2,c=1,d=-2,target=4)
assert valid["solution"] == 10 and valid["residual"] == 0 and valid["excluded"] == (2,)
hole = solve_ratio(a=1,b=-1,c=1,d=-1,target=0)
assert hole["candidate"] == 1 and hole["kind"] == "none" and hole["residual"] is None
for fixed,k,q,kind,candidate,allowed in [
    (6,"0.01","0.025","unique",400,True), (6,"0.01","0.01","none",None,False),
    (6,"0.01","0.005","unique",-1200,False), (0,"0.02","0.02","all",None,True),
    (0,"0.02","0.03","none",0,False)]:
    result = principal_for_fee_target(fixed_fee=fixed,fee_rate=k,target_fraction=q)
    assert (result["kind"],result["candidate"],result["admissible"]) == (kind,candidate,allowed)
assert 6+Q("0.01")*400 == 10 and Q(10,400) == Q("0.025")
print("PASS: lab source and output, six worked answers and five fee branches",flush=True)
subprocess.run([sys.executable, "-B", code / "check_section_2_03.py"], check=True)
