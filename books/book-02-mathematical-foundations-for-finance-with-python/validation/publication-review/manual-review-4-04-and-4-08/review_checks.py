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
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-04/4.04-dictionaries.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-04/4.08-numerical-conditioning-and-model-limits.md"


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

    files = ["examples.py","dictionaries_lab.py","scenarios.py"]
    for name,content in zip(files,("\n".join(intro),lab,example),strict=True):
        write(name,content)
    modules = ["section_4_02.py","section_4_03.py","section_4_08.py","check_section_4_08.py"]
    for name in modules:
        write(name,(folder/name).read_text(encoding="utf-8"))
    run(files[0])
    suite = ("-m","unittest","-v","dictionaries_lab")
    for opts in [(),("-O",),("-OO",)]:
        log = run(*opts,*suite)
        assert "Ran 6 tests" in log and log.endswith("OK")
        if not opts:
            print(log)
    print("PASS five introductory examples and six unit tests normally and under -O and -OO")
    print(run("-c", """
from decimal import Decimal as D
from dictionaries_lab import index_payments as index
from itertools import product
from examples import payment
copy=payment.copy()
copy['payment_id']=copy.pop('payment_id')
assert copy==payment and list(copy)!=list(payment)
del copy['amount']
assert copy.get('amount') is None
try:
    copy['amount']
except KeyError:
    pass
else:
    raise AssertionError
notes={'notes':[]}
notes.copy()['notes'].append('reviewed')
assert notes['notes']==['reviewed']
ids=['P001','p001',' P001 ']
assert len(set(ids))==3 and len({s.strip() for s in ids})==2
assert len({s.strip().casefold() for s in ids})==1
assert len({1:'first',True:'second',1.0:'third'})==1
assert len({(s,'P001') for s in ('A','B')})==2
good=bad=0
for keys in product(ids+['P002'],repeat=3):
    for vals in product(['-25','0','100.00'],repeat=3):
        rows=[dict(payment,payment_id=k,amount=D(v)) for k,v in zip(keys,vals)]
        original=[r.copy() for r in rows]
        try:
            output=index(rows)
        except ValueError as exc:
            assert len(set(keys))<3 and 'duplicate' in str(exc)
            bad+=1
        else:
            assert list(output)==list(keys) and len(set(keys))==3
            for key,row in zip(keys,rows):
                assert output[key]==row and output[key] is not row
                assert output[key]['amount'] is row['amount']
            good+=1
        assert original==rows
print('PASS dictionary exercises and index checks:',good,'accepted,',bad,'duplicate cases rejected')
"""))
    run(files[2])
    for name in modules[-2:]:
        print(run(name))
    print(run("-c", """
from decimal import Decimal as D, localcontext
import math
from section_4_08 import central_difference, implied_continuous_rate, continuous_future_value
from scenarios import two_year_balance
with localcontext() as ctx:
    ctx.prec=100
    for first,second in [('0.02','0.08'),('0.05','0.05')]:
        for amount in (0,10):
            expected=D(100)*D('0.10').exp()-D(amount)*D(second).exp()
            assert math.isclose(two_year_balance(float(first),float(second),amount),float(expected),rel_tol=1e-14)
            print(first,second,'withdrawal',amount,'balance',format(expected,'.10f'))
    for k in range(-50,51):
        dr=D(k)/10000
        for t in (1,5,10,20,30,50):
            expected=(t*dr).exp()-1
            base=continuous_future_value(1000,.05,t)
            observed=continuous_future_value(1000,.05+float(dr),t)/base-1
            assert math.isclose(observed,float(expected),rel_tol=1e-12,abs_tol=2e-15)
    assert [format(D(x).ln()*100,'.4f') for x in ('0.999999','1.002001')]==['-0.0001','0.1999']
    print('PASS 606 rate scenarios and implied-rate range')
steps=(10.,1.,.1,.01,.001,1e-5,1e-7,1e-9,1e-11,1e-13)
errors=[abs(central_difference(lambda f: implied_continuous_rate(100,f,5),150,h)-1/750) for h in steps]
for h,e in zip(steps,errors):
    print(h,e)
assert steps[errors.index(min(errors))]==.001
assert [format(errors[k],'.2e') for k in (0,4,9)]==['1.98e-06','2.04e-14','5.16e-05']
print('PASS published Linux finite-difference table')
"""))
    print(run("-m","mypy","--version"))
    print(run("-m","mypy","--strict","--cache-dir=/dev/null",*files,*modules))
