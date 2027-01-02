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
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-04/4.03-tuples.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-04/4.07-stable-numerical-evaluation.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
*intro,lab = blocks(first)
assert len(intro)==5
example, = blocks(second)
folder = second.parent / "code"
with TemporaryDirectory() as tmp:
    def write(name, content):
        (Path(tmp)/name).write_text(content, encoding="utf-8")

    def run(*args, success=True):
        result = subprocess.run([sys.executable, "-B", *args], cwd=tmp, text=True, capture_output=True)
        assert (result.returncode == 0) == success, (args, result.stdout, result.stderr)
        return (result.stdout+result.stderr).strip()

    files = ["examples.py","tuples_lab.py","stable_example.py"]
    for name,content in zip(files,("\n".join(intro),lab,example),strict=True):
        write(name,content)
    modules = ["section_4_0%d.py" % k for k in (2,3,4,6,7)]
    modules.extend(["check_section_4_06.py","check_section_4_07.py"])
    for name in modules:
        write(name,(folder/name).read_text(encoding="utf-8"))
    run(files[0])
    suite = ("-m","unittest","-v","tuples_lab")
    for opts in [(),("-O",),("-OO",)]:
        log = run(*opts,*suite)
        assert "Ran 6 tests" in log and log.endswith("OK")
        if not opts:
            print(log)
    print("PASS five introductory listings, six unit tests normally and under -O and -OO")
    print(run("-c", """
from decimal import Decimal as D
from tuples_lab import positive_period_flows as select
from itertools import product
from examples import flow, amount_and_gain
for entry in ((),(1,),(2,D(3),'USD')):
    try:
        period,amount=entry
    except ValueError:
        continue
    raise AssertionError
assert amount_and_gain(D('200'),D('175'))==(D('175'),D('-25'))
assert flow[:1]==(2,) and flow[99:]==()
try:
    flow[0]=3
except TypeError:
    pass
else:
    raise AssertionError
pairs=[(1000,D('1.00')),(0,D('2')),(1000,D('1.00'))]
assert select(pairs)==pairs
cases=0
for seq in product([(i,D(a)) for i in (0,3,1000) for a in ('-2','-0','0','1.23','4')],repeat=3):
    source=list(seq)
    result=select(source)
    assert tuple(source)==seq and result is not source
    expected=[pair for pair in seq if pair[1]>0]
    assert result==expected
    for out,original in zip(result,expected,strict=True):
        assert out is not original and out[1] is original[1]
    cases+=1
print("PASS tuple exercises, negative gain and",cases,"selection cases")
"""))
    for name in [files[2],*modules[-3:]]:
        print(run(name))
    print(run("-c", """
from fractions import Fraction as F
from itertools import product
import math
from section_4_06 import _unit_product
from section_4_07 import cumulative_simple_change as simple, cumulative_log_change as log
grid=(-.75,-.5,-.1,0.,.1,.5,1.,3.,1e-210,-1e-210)
for rates in product(grid,repeat=4):
    exact=math.prod(1+F(r) for r in rates)
    assert _unit_product(list(rates))==(exact==1)
print("PASS 10000 exact product comparisons")
for exp in range(1,324):
    x=float('1e-'+str(exp))
    exact=-F(x)**2
    assert exact<0
    for rates in ((x,-x),(-x,x)):
        if float(exact)==0:
            for fn in (log,simple):
                try:
                    fn(rates)
                except OverflowError:
                    continue
                raise AssertionError((rates,fn))
        else:
            assert math.isclose(simple(rates),float(exact),rel_tol=1e-13,abs_tol=0)
print("PASS 646 opposite-return pairs across 323 orders of magnitude")
for rates in [(1.,-.5),(3.,-.75),(-.5,3.,-.5),()]:
    assert simple(rates)==log(rates)==0
print("PASS exact recoveries and empty sequence")
"""))
    print(run("-m","mypy","--version"))
    print(run("-m","mypy","--strict","--cache-dir=/dev/null",*files,*modules))
