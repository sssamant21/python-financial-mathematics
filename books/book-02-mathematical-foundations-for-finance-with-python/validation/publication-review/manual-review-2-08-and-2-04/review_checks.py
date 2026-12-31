"""Run from a source checkout with assertions enabled."""
from contextlib import redirect_stdout
from decimal import Decimal as D
from fractions import Fraction as Q
from io import StringIO
from math import isclose
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Run without -O")
root = Path(__file__).resolve().parents[5]
first = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.08-range-and-financial-time-periods.md").read_text(encoding="utf-8")
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-02/2.04-powers-roots-and-fractional-exponents.md"
lesson = second.read_text(encoding="utf-8")
pattern = r"```python\n(.*?)\n```"
blocks = re.findall(pattern, first, re.S)
assert len(blocks) == 41


def run(source):
    with redirect_stdout(StringIO()) as out:
        exec(source, {})
    return out.getvalue().splitlines()


rows = {i:run(b) for i,b in enumerate(blocks,1)}
for i, labels in {1:[1,2,3,4,5],5:[0,1,2,3],6:[1,2,3],10:list(range(1,13)),
                  11:list(range(1,37)),13:list(range(1,9)),14:list(range(1,25)),
                  18:[5,4,3,2,1],24:[1,2,3],25:[1,2,3,4],33:list(range(1,13))}.items():
    assert rows[i] == list(map(str, labels))
assert rows[2] == ["[0, 1, 2, 3, 4, 5]","[1, 2, 3, 4, 5]","[1, 3, 5]"]
assert rows[3] == ["[0, 1, 2, 3, 4]"]
for i in (4,12,26,27,32):
    assert rows[i] == ["[1, 2, 3, 4, 5]"]
assert rows[7] == ["Year "+x for x in rows[1]]
assert rows[31] == rows[1]+rows[7]
assert rows[15] == rows[16] == ["[0, 3, 6, 9, 12]"]
assert rows[17] == ["Checkpoint at month "+str(x) for x in (0,3,6,9,12)]
assert rows[19] == ["Payment "+x for x in rows[10]]
assert rows[22] == rows[36] == rows[37] == ["200","300","500"]
assert rows[23] == rows[38] == ["1 200","2 300","3 500"]
assert rows[28] == ["[0, 1, 2]"] and rows[29] == ["[1, 2, 3]"]
for i, start, stop in [(30,1,13),(34,1,12),(35,0,13)]:
    assert rows[i] == [str(list(range(start,stop)))]
for i, start, n, principal, factor in [(8,1,5,10000,Q(21,20)), (9,0,6,5000,Q(26,25))]:
    assert len(rows[i]) == n
    for t,line in enumerate(rows[i],start):
        label,value = line.split()
        assert int(label)==t and Q(value)==principal*factor**t
for i in (20,40):
    assert len(rows[i]) == 12
    for t,line in enumerate(rows[i],1):
        label,value=line.split()
        assert int(label)==t and D(value)==(12000-1000*t if i==20 else 500*t)
assert rows[39] == ["Period "+str(t)+": "+v for t,v in enumerate(
    ["10000.00","10500.00","11025.00","11576.25","12155.06","12762.82"])]
assert len(rows[41]) == 5
for t,line in enumerate(rows[41],1):
    label,value=line.split()
    assert int(label)==t and abs(Q(value)-Q(50,53)**t)<Q(1,10**26)
pv = sum(amount*Q(20,21)**t for t,amount in enumerate([200,300,500],1))
assert abs(Q(rows[21][0])-pv)<Q(1,10**24)
assert round(pv,2)==Q('894.50') and round(pv*Q(21,20),2)==Q('939.23')
for n in (True,0,1,100,101,1.5):
    try:
        result=run(blocks[32].replace("= 12","= "+repr(n),1))
    except ValueError:
        assert type(n) is not int or n not in (1,100)
    else:
        assert type(n) is int and n in (1,100) and len(result)==n
print("PASS: 41 isolated examples, six horizon cases, both timing conventions")
code = second.parent / "code"
lab = code / "section_2_04.py"
assert re.findall(pattern, lesson, re.S) == [lab.read_text(encoding="utf-8").rstrip()]
actual = subprocess.check_output([sys.executable, "-B", lab], text=True)
assert "\n"+actual+"```" in lesson
print(actual,end="")
sys.path.insert(0,str(code))
from section_2_04 import integer_power,real_root,infer_period_rate
assert [integer_power(x,n) for x,n in [('3/2',-2),(7,0),(0,3)]] == [Q(4,9),1,0]
assert 0**0==1
for n in (-1,0):
    try:
        integer_power(0,n)
    except ValueError:
        continue
    raise AssertionError(n)
a=Q(2)
assert a**5*a**-2==a**3 and (a**2)**3==a**6 and a**5+a**-2==Q('32.25')
assert real_root((-7)**2,2)==7 and (-7)**2==7**2
assert real_root(81,4)**3==27 and real_root(32,5)**-2==0.25 and real_root(-27,3)==-3
try:
    real_root(-16,4)
except ValueError:
    pass
else:
    raise AssertionError("negative fourth root accepted")
for p,end,n,r in [(500,605,2,0.10),(1000,729,3,-0.10)]:
    got=infer_period_rate(initial_value=p,final_value=end,periods=n)
    assert isclose(got["period_rate"],r) and isclose(p*(1+r)**n,end)
for end in (1000,729):
    try:
        infer_period_rate(initial_value=1000,final_value=end,periods=0)
    except ValueError:
        continue
    raise AssertionError("zero periods accepted")
tiny=infer_period_rate(initial_value=1,final_value=1.0000000000000002,periods=120)
assert tiny["growth_factor"]==1 and 1.84e-18<tiny["period_rate"]<1.86e-18
print("PASS: lab parity, six worked answers and near-zero rate",flush=True)
subprocess.run([sys.executable,"-B",code/"check_section_2_04.py"],check=True)
