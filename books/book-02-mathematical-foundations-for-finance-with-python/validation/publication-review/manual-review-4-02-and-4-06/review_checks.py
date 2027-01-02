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
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-04/4.02-lists.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-04/4.06-products-and-additive-log-changes.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
*intro,lab = blocks(first)
assert len(intro)==7
example, = blocks(second)
folder = second.parent / "code"
with TemporaryDirectory() as tmp:
    def write(name, content):
        (Path(tmp)/name).write_text(content, encoding="utf-8")

    def run(*args, success=True):
        result = subprocess.run([sys.executable, "-B", *args], cwd=tmp, text=True, capture_output=True)
        assert (result.returncode == 0) == success, (args, result.stdout, result.stderr)
        return (result.stdout+result.stderr).strip()

    files = ["examples.py","lists_lab.py","returns_example.py"]
    for name,content in zip(files,("\n".join(intro),lab,example),strict=True):
        write(name,content)
    modules = ["section_4_02.py","section_4_03.py","section_4_06.py","check_section_4_06.py"]
    for name in modules:
        write(name,(folder/name).read_text(encoding="utf-8"))
    run(files[0])
    suite = ("-m","unittest","-v","lists_lab")
    for opts in [(),("-O",),("-OO",)]:
        log = run(*opts,*suite)
        assert "Ran 6 tests" in log and log.endswith("OK")
        if not opts:
            print(log)
    print("PASS seven introductory listings and six methods normally, under -O and under -OO")
    print(run("-c", """
from decimal import Decimal as D
from lists_lab import positive_cash_flows
from itertools import product
from examples import cash_flows
assert cash_flows.index(D('400')) == 1
original=cash_flows.copy()
try:
    cash_flows.pop(len(cash_flows))
except IndexError:
    assert cash_flows==original
else:
    raise AssertionError
def indexed(values):
    positive_cash_flows(values)
    return [(k,x) for k,x in enumerate(values) if x>0]
assert indexed(list(map(D,('-1000','400','0','400','100'))))==[(1,D(400)),(3,D(400)),(4,D(100))]
cases=0
for n in range(6):
    for seq in product(list(map(D,('-1','-0','0','1.00','2'))),repeat=n):
        values=list(seq)
        result=positive_cash_flows(values)
        expected=[v for v in seq if v>0]
        assert result is not values and tuple(values)==seq
        assert all(a is b for a,b in zip(result,expected,strict=True))
        cases+=1
print('PASS out-of-range pop, paired indexes, and',cases,'list selections')
"""))
    run(files[2])
    for name in modules[-2:]:
        print(run(name))
    print(run("-c", """
from itertools import product
from fractions import Fraction as F
import math
import section_4_06 as lab
grid=(-.5,-.25,0,.125,.5,1.)
for path in product(grid,repeat=4):
    factor=math.prod(1+F(v) for v in path)
    assert math.isclose(lab.cumulative_simple_return(path),float(factor-1),rel_tol=1e-12,abs_tol=1e-15)
    assert math.isclose(lab.cumulative_log_return(path),math.log(float(factor)),rel_tol=1e-12,abs_tol=1e-15)
for a,b,k in product(grid,grid,range(17)):
    w=k/16
    result=lab.portfolio_log_return((a,b),(w,1-w))
    mean=w*math.log1p(a)+(1-w)*math.log1p(b)
    if a==b or k in (0,16):
        assert math.isclose(result,mean,abs_tol=1e-15)
    else:
        assert result>mean
print('PASS 1296 four-period paths and 612 portfolio comparisons')
"""))
    assert F(110,100)*F(152,160)-1==F(45,1000)
    assert F(110,100)*F(95,100)*F(108,100)-1==F(1286,10000)
    assert format(math.log(1.05),'.5f')=='0.04879'
    assert format(math.log(1.08)/2,'.5f')=='0.03848'
    print("PASS deposit, compound return and displayed portfolio log values")
    print(run("-m","mypy","--version"))
    print(run("-m","mypy","--strict","--cache-dir=/dev/null",*files,*modules))
