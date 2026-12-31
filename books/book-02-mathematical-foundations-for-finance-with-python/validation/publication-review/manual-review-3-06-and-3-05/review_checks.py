"""Run with assertions enabled in a trusted checkout."""
import io
import re
import subprocess
import sys
from contextlib import redirect_stdout
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
from itertools import permutations

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[5]
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.06-variable-scope.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-03/3.05-piecewise-functions-and-thresholds.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
ns = {}
examples = blocks(first)
assert len(examples) == 19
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
for rate in (-10,0,3,7,10):
    project = ns["make_projector"](D(rate)/100)
    for periods in range(11):
        assert F(project(D(1000),periods)) == 1000*F(100+rate,100)**periods
for order in permutations([-10,3,7]):
    results = {r:ns["project_balance"](D(1000),D(r)/100,2) for r in order}
    assert results == {-10:810,3:D("1060.90"),7:D("1144.90")}
a,b = ns["make_running_total"](),ns["make_running_total"]()
assert [a(D(100)),b(D(70)),a(D(-20)),b(D(5))] == [100,70,80,75]
assert ns["sum_cash_flows"]([]) == 0
for ending in (90,100):
    try:
        ns["incomplete_gain"](D(100),D(ending))
    except UnboundLocalError:
        pass
    else:
        raise AssertionError("Expected unbound local")
print("PASS Book 1: 19 blocks, normal lab, both optimized runs rejected, 55 projections, six orderings, separate accumulators and error paths",flush=True)
folder = second.parent / "code"
sys.path.insert(0,str(folder))
for script in ("section_3_05.py","check_section_3_05.py"):
    subprocess.run([sys.executable,"-B",script],cwd=folder,check=True)
lab, = blocks(second)
exec(lab,{})
from section_3_05 import marginal_tier_fee,flat_tier_fee
table = second.read_text(encoding="utf-8").split("| Amount | Flat fee | Marginal-tier fee |")[1]
for row in table.splitlines()[2:7]:
    x,flat,marginal = map(F,row.strip("|").split("|"))
    assert (flat_tier_fee(x),marginal_tier_fee(x)) == (flat,marginal)
assert [3 if x<50 else 7 for x in (49,50,51)] == [3,7,7]
assert [F(2*min(x,200)+3*max(x-200,0),100) for x in (200,300)] == [4,7]
assert [4 if x<=100 else 8 for x in (99,100,101)] == [4,4,8]
assert [q*(15 if q<5 else 12) for q in (4,5,6)] == [60,60,72]
assert [9*q-(50 if q<=20 else 100) for q in (20,21)] == [130,89]
assert marginal_tier_fee(100) == 1 and marginal_tier_fee("100.01") != F(10001,10000)
print("PASS Book 2: inline checks, fee table and all six exercise calculations")
