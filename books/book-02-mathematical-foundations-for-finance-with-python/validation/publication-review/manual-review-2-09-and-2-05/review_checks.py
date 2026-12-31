"""Run from a trusted checkout with Python 3.11+ and assertions enabled."""
import re
import subprocess
import sys
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from pathlib import Path

root = Path(__file__).resolve().parents[5]
first = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.09-nested-control-flow.md").read_text(encoding="utf-8")
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-02/2.05-quadratic-equations.md"
pattern = chr(96)*3 + 'python\n(.*?)\n' + chr(96)*3
blocks = re.findall(pattern, first, re.S)


def run(block):
    with redirect_stdout(StringIO()) as out:
        exec(block, {})
    return out.getvalue().splitlines()


lines = [[]] + [run(b) for b in blocks]
assert list(map(len, lines[1:])) == [12,1,4,1,1,1,12,36,36,36,9,9,5,3,4,3,3,18,6,1,1,36,15,1,2]
assert [int(x.split()[-1]) for x in lines[10]] == list(range(1,37))
for i, amount in enumerate(["100,000", "105,000", "110,250"]):
    assert all(s.endswith(amount+".00") for s in lines[9][12*i:12*i+12])
for s, (g,r) in zip(lines[12], [(g,r) for g in (2,3,7) for r in (6,7,8)]):
    assert s.startswith(f"g={g}.0%, r={r}.0%, ")
    assert ("Skipped" in s) if r <= g else s.endswith(f"${100000*(100+g)/(r-g):,.2f}")
assert round(2100/1.08**5,2) == 1429.22
assert lines[13][-1].startswith("Zero")
assert lines[16][-1] == lines[17][-1] == "Grand total: 750"
assert lines[20] == ["2400"] and lines[21] == ["Approved"]
assert lines[22][-1].endswith("316,000.00")
for i, rate in enumerate([4,7,10]):
    assert lines[23][5*i+4].endswith(f"{50000*(1+rate/100)**5:,.2f}")
for score, tier in zip([679,680,719,720,759,760], [0,3,3,2,2,1]):
    for ratio in ["0.40","0.41"]:
        result = run(blocks[23].replace("740",str(score)).replace("0.32",ratio))[0]
        if tier and ratio == "0.40":
            assert result == f"Eligible — Tier {tier}"
        else:
            assert result.startswith("Not eligible")
assert lines[25][0].endswith("Approve") and lines[25][1].endswith("Reject")
print("PASS 25 isolated examples, terminal grid, totals, dates and 12 eligibility combinations", flush=True)

lesson = second.read_text(encoding="utf-8")
code = second.parent / "code"
lab = code / "section_2_05.py"
assert re.findall(pattern, lesson, re.S) == [lab.read_text(encoding="utf-8").rstrip()]
actual = subprocess.check_output([sys.executable,"-B",lab], text=True)
assert chr(10)+actual+chr(96)*3 in lesson
sys.path.insert(0,str(code))
from section_2_05 import solve_quadratic

for a,b,c,roots in [(1,-7,12,(3,4)), (1,-8,7,(1,7)), (1,6,9,(-3,)),
                    (1,0,4,()), (2,0,-3,None), ("-0.1",10,-160,(20,80)),
                    (200,400,-42,(Q(-21,10),Q(1,10)))]:
    report = solve_quadratic(a=a,b=b,c=c)
    assert report["exact_roots"] == roots
    if roots is None:
        assert report["spread_squared"] == Q(3,2)
    for x in roots or ():
        assert Q(a)*x*x+b*x+c == 0
    if c == -160:
        assert [x for x in roots if 0 <= x <= 60] == [20]
    if c == -42:
        assert [x for x in roots if x > -1] == [Q(1,10)]
print("PASS lab text and output, seven quadratic cases and model restrictions", flush=True)
for check in ["check_section_2_05.py","check_quadratic_cancellation.py"]:
    subprocess.run([sys.executable,"-B",code/check], check=True)
