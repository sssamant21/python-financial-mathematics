"""Run with Python 3.12 and mypy 2.5.0 in a trusted checkout."""
import decimal
import re
import subprocess
import sys
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[5]
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.08-docstrings-and-financial-assumptions.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-03/3.07-convexity-and-concavity-intuition.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
examples = blocks(first)
inspection, inspect_more, cash, lab = examples
expected, = blocks(first,"text")
folder = second.parent / "code"
with TemporaryDirectory() as tmp:
    def write(name, content):
        (Path(tmp)/name).write_text(content, encoding="utf-8")

    def run(*args, success=True):
        result = subprocess.run([sys.executable, *args], cwd=tmp, text=True, capture_output=True)
        assert (result.returncode == 0) == success, (args, result.stdout, result.stderr)
        return result.stdout.strip()

    write("inspection.py", inspection+"\n"+inspect_more)
    write("cash_flow.py", cash)
    write("docstrings_lab.py", lab)
    run("inspection.py")
    assert run("docstrings_lab.py") == expected.strip()
    assert not run("-c", "import docstrings_lab as m; m.run_contract_checks()")
    for opt in ("-O","-OO"):
        assert "PASS" not in run(opt, "docstrings_lab.py", success=False)
    for module, count in [("cash_flow.py",1),("docstrings_lab.py",5)]:
        assert f"{count} passed" in run("-m","doctest","-v",module)
    print(expected, "PASS: inspection, cash flow, import and optimized execution guards", sep="\n")
    write("drift.py", lab.replace("    True","    False",1))
    assert "1 failed" in run("-m","doctest","-v","drift.py",success=False)
    old = "The model excludes contributions, withdrawals, fees, and taxes."
    assert old in lab
    write("claim.py", lab.replace(old,"The model accepts beginning-of-period contributions."))
    assert "5 passed" in run("-m","doctest","-v","claim.py")
    print("PASS: changed output fails and unsupported prose passes as predicted")
    ns = {"__name__":"example"}
    exec(lab, ns)
    project = ns["future_value"]
    for pct in (-10,0,3,7,10):
        for n in range(11):
            assert F(project(D(1000),D(pct)/100,n)) == 1000*F(100+pct,100)**n
    for trap in (True,False):
        with decimal.localcontext() as ctx:
            ctx.Emax = 3
            ctx.traps[decimal.Overflow] = trap
            try:
                project(D(1000),D(9),1)
            except (decimal.Overflow if trap else ValueError):
                pass
            else:
                raise AssertionError("Overflow accepted")
    print("PASS: 55 exact projections and trapped and untrapped overflow")
    for file in folder.glob("*3_07.py"):
        write(file.name,file.read_text(encoding="utf-8"))
    write("shape.py", blocks(second)[0])
    run("shape.py")
    print(run("section_3_07.py"))
    print(run("check_section_3_07.py"))
    print(run("-m","mypy","--strict","inspection.py","cash_flow.py","docstrings_lab.py","section_3_07.py","check_section_3_07.py"))
sys.path.insert(0,str(folder))
from section_3_07 import total_cost, profit
rows = second.read_text(encoding="utf-8").split("| Quantity | Cost | Revenue | Profit |")[1].splitlines()[2:7]
for i, row in enumerate(rows,3):
    q,c,r,p = map(int,row.strip("|").split("|"))
    assert q == i and (c,r,p) == (total_cost(q),25*q,profit(q))
assert (total_cost(4)+total_cost(6))/2 == 117 and total_cost(5)==115
assert (profit(4)+profit(6))/2 == 8 and profit(5)==10
assert [10-(q-F(9,2))**2 for q in (4,5)] == [F(39,4)]*2
assert max(15*q-(q*q+3*q+20) for q in range(5)) == 12
print("PASS: five table rows, scenario means, integer tie and restricted exercise")
