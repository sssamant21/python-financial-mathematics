"""Run with assertions enabled in a trusted checkout using Python 3.12."""
import re
import subprocess
import sys
from contextlib import redirect_stdout
from decimal import Decimal as D, localcontext, Context
from fractions import Fraction as Q
from io import StringIO
from pathlib import Path

root = Path(__file__).resolve().parents[5]
first = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.01-why-functions-matter-in-financial-computing.md").read_text(encoding="utf-8")
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-02/2.10-exercises-and-applied-problems.md"
lesson = second.read_text(encoding="utf-8")
pattern = chr(96)*3 + 'python\n(.*?)\n' + chr(96)*3
blocks = re.findall(pattern,first,re.S)
assert len(blocks)==5
space={}
with localcontext(Context(prec=28)):
    with redirect_stdout(StringIO()) as out:
        for block in blocks:
            exec(block,space)
    print(out.getvalue(),end="")
    assert out.getvalue().splitlines()==[
        "Future value: $16,288.95", "3% per year: $13,439.16",
        "5% per year: $16,288.95", "7% per year: $19,671.51",
        "Closing balance: $1,150.00", "Present value: $100.00"]
    fv = space["future_value"]
    pv = space["present_value"]
    step = space["next_balance"]
    assert Q(space["value"])==10000*Q(21,20)**10
    assert pv(D(125),D(".25"),1)==100
    assert pv(D(110),D(".10"),1)==pv(D(100),D(".10"),0)==100
    assert step(D(1000),D(".05"),D(100))==1150
    assert step(D(1100),D(".05"),D(0))==1155
    cases=0
    for percent in [-50,-5,0,3,5,7,10,25]:
        rate = D(percent)/100
        factor = 1+Q(percent,100)
        for n in range(11):
            assert Q(fv(D(10000),rate,n))==10000*factor**n
            assert abs(Q(pv(D(110),rate,n))-110/factor**n)<Q(1,10**20)
            cases+=1
        end = sum(pv(D(100),rate,i) for i in range(1,6))
        start = sum(pv(D(100),rate,i) for i in range(5))
        assert abs(start-end*(1+rate))<D("1e-21")
    print("PASS five sequential blocks, timing, known balances,", cases, "rate/term pairs and eight annuity checks")

for prefix,count,answer_pattern in [("E",12,r"^\| (E\d\d) \|"),("A",8,r"^\*\*(A\d\d)\.")]:
    expected = [f"{prefix}{i:02}" for i in range(1,count+1)]
    assert re.findall(r"^\*\*("+prefix+r"\d\d) —",lesson,re.M)==expected
    assert re.findall(answer_pattern,lesson,re.M)==expected
for label in ["## 2.10.4","### Integrated mini-case solutions"]:
    part=lesson.split(label)[1].split("\n##")[0]
    assert re.findall(r"^(\d)\. ",part,re.M)==list("1234567")
for x in [Q(-2),Q(1,3),Q(5)]:
    assert 3*(2*x-5)-2*(x+4)==4*x-23
assert 5*(2*5-3)==3*5+20==35
x=Q(7,2)
assert (x+1)/(x-2)==3
assert [x for x in range(-8,9) if x*x==49]==[-7,7]
assert 3**2==9 and 3**3==27
assert [q for q in range(-1,8) if q*q-7*q+12==0]==[3,4]
assert 4**2-4*8==-16
for i in range(-10,1101):
    x=Q(i,10)
    assert (-3*x+12>=0)==(x<=4)
    assert (abs(x-100)<=5)==(95<=x<=105)
assert 20+30==50 and 2*20+3*30==130
assert 2*10==20 and 2*10!=21
assert -50+150==100 and Q(4,100)*-50+Q(6,100)*150==7
assert max((4*x+6*(100-x))/Q(100) for x in range(101))==6
assert 12*100-50==1150
for price,cost,fixed,target,be,least in [(25,15,1200,255,120,146),(18,12,900,125,150,171)]:
    profits=[price*i-cost*i-fixed for i in range(301)]
    assert profits.index(0)==be and target not in profits
    assert next(i for i,p in enumerate(profits) if p>=target)==least
    assert profits[least-1]<target<profits[least]
assert (25-15)*150-1200==300 and (18-12)*200-900==300
assert all((18-18)*x-900==-900 for x in range(201))
assert 6*170-900==120 and 6*171-900==126
assert Q(-13,1000)==Q("-0.013")
assert [x for x in range(10) if x*(x-2)==4*(x-2)]==[2,4]
for units in range(1,11):
    for target in [-51,-50,-49,0,1]:
        price=Q(target+50,units)
        assert price*units-50==target and (price>=0)==(target>=-50)
print("PASS E01–E12, A01–A08 and seven case identifiers, algebra, boundaries and whole-unit enumeration",flush=True)
code=second.parent/"code"
checks=sorted(code.glob("check_*.py"))
assert len(checks)==11
for check in checks:
    result=subprocess.run([sys.executable,"-B",check.name],cwd=code,check=True,text=True,capture_output=True)
    print(check.name,(result.stdout or result.stderr).strip(),flush=True)
    if check.name=="check_section_2_10.py":
        assert result.stdout.strip()=="PASS: Section 2.10 reference checks"
        assert result.stdout.strip() in lesson
