"""Run from a trusted checkout with Python 3.11+ and assertions enabled."""
import re
import subprocess
import sys
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from pathlib import Path

root = Path(__file__).resolve().parents[5]
first = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.10-break-continue-and-loop-control.md").read_text(encoding="utf-8")
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-02/2.06-inequalities-and-absolute-values.md"
pattern = chr(96)*3 + 'python\n(.*?)\n' + chr(96)*3
blocks = re.findall(pattern, first, re.S)


def run(block):
    with redirect_stdout(StringIO()) as out:
        exec(block, {})
    return out.getvalue().splitlines()


lines = [[]] + [run(b) for b in blocks]
assert len(blocks) == 25 and all(lines[1:])
assert lines[1] == ["25", "40"]
assert lines[2][-1].endswith("13,382.26")
assert lines[3] == list(map(str,range(1,10)))
assert "10: $107,946.25" in lines[4][0] and "year 2" in lines[5][0]
due = Q(10000)
for month in range(1,13):
    due *= Q(101,100)
    paid = min(900,due)
    due -= paid
    assert lines[6][month-1] == f"Month {month}: paid ${float(paid):,.2f}, owe ${float(due):,.2f}"
assert due == 0 and lines[6][-1].endswith("Month 12")
assert lines[7] == lines[22] == ["Target reached in year 10."]
assert run(blocks[6].replace("0.08","0.00")) == lines[8]
assert run(blocks[6].replace("= 50","= 10")) == lines[7]
assert lines[9] == ["120"] and lines[10] == lines[11][:4]
assert lines[11][-1].endswith("2")
assert lines[12] == ["Processed: 3","Missing: 1","Zero: 2"]
assert sum(s.startswith("Skip") for s in lines[13]) == 2
assert lines[14][0].endswith("395") and lines[15][-1].endswith("period 4")
for i,years in [(16,[1,2]),(17,[1,2,4,5])]:
    assert lines[i] == [f"{s} {y}" for s in range(1,4) for y in years]
assert lines[18] == ["Scenario 2, period 2"]
assert lines[19] == lines[20] == ["Target was not reached within the projection."]
assert run(blocks[20].replace("False]","True]")) == ["Succeeded on attempt 3"]
assert "without success" in lines[21][0]
assert "minimum balance in year 0" in run(blocks[21].replace("50000.00","10000.00"))[0]
assert lines[23][-1].endswith("105,242.60")
for horizon in [0,10,11]:
    assert ("not reached" in run(blocks[22].replace("= 30",f"= {horizon}"))[0]) == (horizon < 11)
assert "Year 0" in run(blocks[22].replace("50000.00","100000.00"))[0]
assert lines[24][-1] == "Evaluated: 8, skipped: 1, total: 9"
assert "Period 4" in lines[25][0]
assert "Period 5" in run(blocks[24].replace("48000.00","50000.00"))[0]
print("PASS 25 isolated examples, 12 payments, target dates, retries, nested exits and counts", flush=True)

lesson = second.read_text(encoding="utf-8")
code = second.parent / "code"
lab = code / "section_2_06.py"
assert re.findall(pattern, lesson, re.S) == [lab.read_text(encoding="utf-8").rstrip()]
actual = subprocess.check_output([sys.executable,"-B",lab], text=True)
assert chr(10)+actual+chr(96)*3 in lesson
sys.path.insert(0,str(code))
from section_2_06 import interval, intersect, contains, absolute_band, linear_upper

bound = linear_upper(coefficient=-3,constant=5,limit=11,strict=True)
assert bound == interval(-2,left_closed=False)
assert intersect(bound,interval(0)) == interval(0)
band = absolute_band(coefficient=2,constant=-6,threshold=4)
assert intersect(band,interval(upper=4,right_closed=False)) == interval(1,4,right_closed=False)
for i in range(-40,1301):
    x = Q(i,10)
    assert (5-3*x<11) == contains(bound,x)
    assert (abs(2*x-6)<=4 and x<4) == (1<=x<4)
    assert (abs(x-5)>2) == (x<3 or x>7)
    assert (abs(x-5)<=0) == (x==5) and not abs(x-5)<0
    profit = (12-x/10)*x-(160+2*x)
    assert (profit>0 and 0<=x<=60 and 12-x/10>=0) == (20<x<=60)
    if x != 5:
        ratio = (x-2)/(x-5)
        assert (ratio>=0) == (x<=2 or x>5)
        assert (ratio>0) == (x<2 or x>5)
weights = absolute_band(coefficient=1,constant="-0.6",threshold="0.15")
allowed = intersect(weights,interval(0,"0.70"))
assert allowed == interval("0.45","0.70")
assert intersect(allowed,interval("0.70",left_closed=False)) is None
assert intersect(allowed,interval("0.70")) == interval("0.70","0.70")
assert max(i for i in range(10001) if 4000<=i<=6000 and i<5500) == 5499
print("PASS lab source and output, six exercises, 1,341 grid points and discrete cap", flush=True)
subprocess.run([sys.executable,"-B",code/"check_section_2_06.py"],check=True)
