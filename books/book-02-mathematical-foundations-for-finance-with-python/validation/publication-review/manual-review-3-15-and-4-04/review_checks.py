"""Run with Python 3.12 and mypy 2.5.0 in a trusted checkout."""
import decimal
import re
import subprocess
import sys
from decimal import Decimal as D
import math
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[5]
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.14-chapter-project-financial-mathematics-function-library.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-04/4.04-discrete-and-continuous-compounding.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
lab,tests,demo = blocks(first)
expected, = blocks(first,"text")
example, = blocks(second)
folder = second.parent / "code"
with TemporaryDirectory() as tmp:
    def write(name, content):
        (Path(tmp)/name).write_text(content, encoding="utf-8")

    def run(*args, success=True):
        result = subprocess.run([sys.executable, "-B", *args], cwd=tmp, text=True, capture_output=True)
        assert (result.returncode == 0) == success, (args, result.stdout, result.stderr)
        return (result.stdout+result.stderr).strip()

    exercises = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.15-exercises-and-applied-problems.md"
    solutions = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/solutions/3.15-solutions-and-reference-implementations.md"
    ids = [str(n) for n in range(1,21)]
    assert re.findall(r"^### Exercise (\d+) —", exercises.read_text(), re.M)==ids
    assert re.findall(r"^\*\*(\d+)\.\*\*", solutions.read_text(), re.M)==ids
    assert re.findall(r"^\*\*(\d+)\.\*\*", second.read_text(), re.M)==ids[:8]
    assert re.findall(r"^(\d+)\. ", second.read_text(), re.M)==ids[:8]
    print("PASS numbered exercises and answers, 20 and 8")
    files=["financial_functions.py","test_function_library.py","demo_function_library.py","chapter03_solutions.py","example44.py"]
    for name,content in zip(files,(lab,tests,demo,*blocks(solutions),example),strict=True):
        write(name,content)
    modules = ["section_4_02.py","section_4_04.py","check_section_4_04.py"]
    for name in modules:
        write(name,(folder/name).read_text(encoding="utf-8"))
    suite = ("-m","unittest","-v","test_function_library","chapter03_solutions")
    target = ("-m","unittest","test_function_library.TestFunctionLibrary.test_known_valuations")
    write(files[0],lab.replace("future_amount / growth","future_amount * growth"))
    log=run(*target,success=False)
    failure=next(s for s in log.splitlines() if s.startswith("AssertionError:"))
    assert "146.41" in failure and "100" in failure
    print("Exercise 18, temporary multiplication defect",failure)
    write(files[0],lab)
    print("Restored division",run(*target))
    log=run(*suite)
    assert "Ran 19 tests" in log and log.endswith("OK")
    print(log)
    assert run(files[2])==expected.strip()
    print(expected)
    print(run("-c", """
from decimal import Decimal as D
from fractions import Fraction as F
import financial_functions as finance
from chapter03_solutions import append_flow
assert append_flow(D('1'),None)==[D(1)]
pv=finance.present_value
assert pv(D(0),periodic_rate=D(9),periods=1)==0
try:
    pv(D('1e-1000038'),periodic_rate=D(9),periods=1)
except ArithmeticError:
    pass
else:
    raise AssertionError
assert abs(F(pv(D(1000),periodic_rate=D('.037'),periods=17))-1000*F(1000,1037)**17)<F(1,10**36)
assert F(D('1126.825030131969720661201'))==1000*F(101,100)**12
print('PASS independent rational valuations and subnormal boundary')
"""))
    run(files[4])
    for name in modules[1:]:
        print(run(name))
    with decimal.localcontext() as ctx:
        ctx.prec=70
        balances=[D(1000)*(1+D('.12')/m)**m for m in [1,2,4,12]]+[D(1000)*D('.12').exp()]
        assert [format(x,'.4f') for x in balances]==['1120.0000','1123.6000','1125.5088','1126.8250','1127.4969']
        assert format(1200*(D('1.12')**(D(1)/12)-1),'.4f')=='11.3866'
        print("PASS 70-digit comparison of table and equivalent nominal quote")
    print(run("-m","mypy","--version"))
    print(run("-m","mypy","--strict","--cache-dir=/dev/null",*files,*modules))
