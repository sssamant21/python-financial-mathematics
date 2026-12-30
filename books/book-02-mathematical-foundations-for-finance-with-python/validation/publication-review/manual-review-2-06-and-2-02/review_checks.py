"""Check the examples in this source revision with assertions enabled."""
from fractions import Fraction as Q
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Run without -O")
root = Path(__file__).resolve().parents[5]
first = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.06-while-loops.md").read_text(encoding="utf-8")
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-02/2.02-linear-equations-and-rearrangement.md"
lesson = second.read_text(encoding="utf-8")
pattern = r"```python\n(.*?)\n```"
blocks = re.findall(pattern, first, re.S)


def run(source):
    return subprocess.check_output([sys.executable, "-I", "-B", "-c", source],
                                   timeout=5, text=True).strip()


trace = ["8000.00", "8500.00", "9000.00", "9500.00", "10000.00"]
expected = [
    "3\n2\n1", "10000.00", "12000.00", "8000.00 0", "\n".join(trace),
    "balance = 10000.00\nperiods = 4",
    "1 10500.0000\n2 11025.000000\n3 11576.25000000\n4 12155.0625000000",
    "9000.00\n9700.00\n10400.00",
    "1 600.00 1900.00\n2 600.00 1300.00\n3 600.00 700.00\n4 600.00 100.00\n5 100.00 0.00",
    "3 0.01 True", "\n".join(trace[:-1]), "\n".join(trace[1:]),
    "1 8500.00\n2 9000.00\n3 9500.00\n4 10000.00", "No progress\nFalse",
    "3 9500.00", "Target not reached"
]
for i, (block, answer) in enumerate(zip(blocks, expected, strict=True), 1):
    assert run(block) == answer, i
for start, steps in [('10000',0), ('12000',0), ('9500',1), ('8000',4)]:
    assert run(blocks[5].replace('8000',start)).endswith('periods = ' + str(steps))
for amount in ('0.00','-500.00'):
    assert run(blocks[15].replace('500.00',amount)) == 'Target not reached'
assert run(blocks[15].replace("iterations = 3", "iterations = 4")) == 'Target reached'
assert run(blocks[9].replace('max_steps = 4','max_steps = 2')) == '2 0.02 False'
assert run(blocks[8].replace('2500.00','100.00')) == '1 100.00 0.00'
assert 10000 * Q(105,100)**3 < 12000 < 10000 * Q(105,100)**4
print("PASS: 16 isolated blocks, nine input variations and first growth crossing")
code = second.parent / "code"
lab = code / "section_2_02.py"
assert re.findall(pattern, lesson, re.S) == [lab.read_text(encoding="utf-8").rstrip()]
actual = subprocess.check_output([sys.executable, "-B", lab], text=True)
assert "```text\n" + actual + "```" in lesson
print(actual, end="")
sys.path.insert(0, str(code))
from section_2_02 import solve_linear, principal_for_target, rate_for_target

assert 4*(8-3)+5 == 2*8+9 == 25
for a,b,t,kind,x in [(0,7,7,'all',None),(0,7,8,'none',None),(-3,6,0,'unique',2)]:
    assert solve_linear(coefficient=a,constant=b,target=t) == dict(kind=kind,solution=x)
principal = principal_for_target(target_value=828,period_rate="0.05",fixed_fee=4,fee_rate="0.01")
assert principal["solution"] == 800 and principal["admissible"]
assert 800*Q("1.05")-4-Q("0.01")*800 == 828
rate = rate_for_target(principal=800,target_value=828,fixed_fee=4,fee_rate="0.01")
assert rate["solution"] == Q("0.05") and 800*(1+rate["solution"]-Q("0.01"))-828 == 4
for k,f,a,kind,allowed,x in [(1,0,0,'all',True,None),(1,3,0,'none',False,None),
                            (2,0,100,'unique',False,-100)]:
    result = principal_for_target(target_value=a,period_rate=0,fixed_fee=f,fee_rate=k)
    assert (result['kind'],result['admissible'],result['solution']) == (kind,allowed,x)
assert Q(30,2000)/Q(1,4) == Q("0.06")
for target,kind in [(0,'all'),(30,'none')]:
    assert solve_linear(coefficient=2000*0,constant=0,target=target)["kind"] == kind
print("PASS: source parity, printed output and all six worked answers",flush=True)
subprocess.run([sys.executable, "-B", code / "check_section_2_02.py"], check=True)
