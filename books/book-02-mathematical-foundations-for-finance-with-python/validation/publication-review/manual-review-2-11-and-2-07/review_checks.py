"""Run from a trusted checkout with Python 3.11+ and assertions enabled."""
import re
import subprocess
import sys
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from pathlib import Path

root = Path(__file__).resolve().parents[5]
first = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.11-defensive-input-validation.md").read_text(encoding="utf-8")
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-02/2.07-simultaneous-equations.md"
pattern = chr(96)*3 + 'python\n(.*?)\n' + chr(96)*3
blocks = re.findall(pattern, first, re.S)
from decimal import Decimal as D, localcontext, InvalidOperation


def run(index, **values):
    block = blocks[index-1]
    for name, value in values.items():
        if name == "cash_flows":
            block = block[:block.index("cash_flows = [")] + "cash_flows = []" + block[block.index("]")+1:]
        block, count = re.subn("^"+name+" = .+$", name+" = "+repr(value), block, flags=re.M)
        assert count == 1
    state = {}
    with redirect_stdout(StringIO()) as out:
        exec(block, state)
    return state, out.getvalue().splitlines()


lines = [[]] + [run(i)[1] for i in range(1,len(blocks)+1)]
assert len(blocks) == 17 and all(lines[1:])
assert lines[3] == ["Future value: $11,025.00"]
assert sum(x.endswith("False") for x in lines[5]) == 4
assert lines[12][2].startswith("Period 2")
assert lines[14] == ["Projected balance: $193,484.22"]
assert lines[15] == ["Terminal value: $2,060,000.00"]
assert lines[16][1] == "Processed: 4, missing: 1, non-finite: 0, wrong type: 0"
assert lines[17] == ["Accepted annual rate: 7.50%"]
for years in [None, True, False, -1, 0, 1, 99, 100, 101, 2.5, "20"]:
    result = run(14, years=years)[0]
    assert (result["balance"] is not None) == (type(years) is int and 1<=years<=100)
for bad in [None, True, 0.1, "8%", D("Infinity"), D("-Infinity"), D("NaN"), D("sNaN")]:
    for key in ["initial_investment", "annual_return"]:
        assert run(14, **{key:bad})[0]["balance"] is None
    for key in ["growth_rate", "discount_rate", "terminal_year_cash_flow"]:
        assert run(15, **{key:bad})[0]["terminal_value"] is None
for amount in [D(0),D(-1)]:
    assert run(14, initial_investment=amount)[0]["balance"] is None
    assert run(15, terminal_year_cash_flow=amount)[0]["terminal_value"] is None
assert run(14, annual_return=D(0))[0]["balance"] == 50000
assert run(14, annual_return=D(-1))[0]["balance"] is None
assert len(run(15, growth_rate=D(-1),discount_rate=None)[0]["errors"]) == 2
for rate in [D("-1"), D("0.02"), D("0.03"), D("0.07"), D("0.08")]:
    value = run(15,discount_rate=rate)[0]["terminal_value"]
    assert value == (103000/(rate-D("0.03")) if rate>D("0.03") else None)
assert run(15,discount_rate=D("0.07"))[0]["terminal_value"] == 2575000
assert run(16, cash_flows=(D(-1),None,D("sNaN"),0))[1][-1] == (
    "Processed: 1, missing: 1, non-finite: 1, wrong type: 1")
for trap in [True,False]:
    with localcontext() as ctx:
        ctx.traps[InvalidOperation] = trap
        for raw in ["", " ", "abc", "8%", "NaN", "sNaN", "-Infinity", "Infinity", "-1", "-2", None, True, 0.1]:
            assert run(17,raw_rate=raw)[0]["annual_rate"] is None
        for raw in ["0"," -0.999 ","0.075"]:
            assert run(17,raw_rate=raw)[0]["annual_rate"] == D(raw)
print("PASS 17 isolated examples, horizon and domain limits, missing and non-finite inputs, reconciliation, both trap settings", flush=True)

lesson = second.read_text(encoding="utf-8")
code = second.parent / "code"
lab = code / "section_2_07.py"
assert re.findall(pattern, lesson, re.S) == [lab.read_text(encoding="utf-8").rstrip()]
actual = subprocess.check_output([sys.executable,"-B",lab], text=True)
assert chr(10)+actual+chr(96)*3 in lesson
sys.path.insert(0,str(code))
from section_2_07 import allocation, residuals, solve_system

for a,b,point in [((1,1,18),(3,-1,10),(7,11)), ((20,50,700),(2,1,34),(Q(25,2),9))]:
    assert solve_system(a,b)["point"] == point and residuals(a,b,point) == (0,0)
assert all(residuals(a,b,(u,9)) != (0,0) for u in [12,13])
for t in [-1,0,Q(1,2),10]:
    assert residuals((3,-6,9),(1,-2,3),(3+2*t,t)) == (0,0)
for a,b,kind in [((3,-6,9),(1,-2,3),"line"),((3,-6,9),(1,-2,4),"none"),
                 ((0,0,0),(0,0,0),"all_pairs"),((0,0,2),(1,1,1),"none")]:
    assert solve_system(a,b)["kind"] == kind
for target in range(50,161):
    answer = allocation(budget=2000, rate_one=".03", rate_two=".07", interest=target)
    assert (answer["feasible"]=="unique") == (60<=target<=140)
    assert answer["algebraic"]["point"] == ((140-target)*25,(target-60)*25)
for target,kind in [(20,"segment"),(21,"empty")]:
    answer = allocation(budget=500, rate_one=".04", rate_two=".04", interest=target)
    assert answer["feasible"] == kind
    if target==20:
        lo,hi = answer["x_interval"]
        assert (lo,min(hi,200)) == (0,200)
for a,b,errors in [((0,2,8),(0,0,0),(2,0)),((0,0,0),(0,-6,-24),(0,-6))]:
    assert solve_system(a,b)["kind"] == "line"
    assert residuals(a,b,(3,5)) == errors
    assert residuals(a,b,(Q(-5,2),4)) == (0,0)
print("PASS lab source and output, all six exercises and 111 allocation targets",flush=True)
subprocess.run([sys.executable,"-B",code/"check_section_2_07.py"],check=True)
