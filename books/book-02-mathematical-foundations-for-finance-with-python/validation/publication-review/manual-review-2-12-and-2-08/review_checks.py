"""Run from a trusted checkout with Python 3.11+ and assertions enabled."""
import re
import subprocess
import sys
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from pathlib import Path

root = Path(__file__).resolve().parents[5]
first = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.12-chapter-project-investment-scenario-analyzer.md").read_text(encoding="utf-8")
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-02/2.08-scaling-and-algebraic-validation.md"
pattern = chr(96)*3 + 'python\n(.*?)\n' + chr(96)*3
blocks = re.findall(pattern, first, re.S)
from decimal import Decimal as D, localcontext, ROUND_DOWN

assert len(blocks) == 1 and __debug__
book = root / "books/book-01-python-foundations-for-financial-mathematics/"
subprocess.run([sys.executable, "-B", "qa/book1-audit/test_ch02_report.py"],cwd=book,check=True)


def project(**inputs):
    source = blocks[0]
    for key,value in inputs.items():
        pattern_key = r"^return_scenarios = \[[^]]*\]" if key=="return_scenarios" else "^"+key+" = .+$"
        source,n = re.subn(pattern_key, key+" = "+repr(value), source, flags=re.M)
        assert n==1
    state = {}
    with redirect_stdout(StringIO()) as out:
        exec(source,state)
    return state,out.getvalue()


base,output = project()
with localcontext() as ctx:
    ctx.prec = 5
    ctx.rounding = ROUND_DOWN
    assert project()[1] == output and ctx.prec==5 and ctx.rounding==ROUND_DOWN
for result, rate, year in zip(base["results"],[3,5,7,9],[12,10,9,8],strict=True):
    r = Q(rate,100)
    def balance(t):
        factor = (1+r)**t
        return 25000*factor+5000*(factor-1)/r
    assert all(balance(t)<100000 for t in range(year))
    assert balance(year)>=100000 and result["target_year"]==year
    assert abs(Q(result["ending_balance"])-balance(year)) < Q(1,10**20)
    cents = round(balance(year)*100)
    label = f"${cents//100:,}.{cents%100:02}"
    assert f"| {rate}% | {year} | {label} |" in first and label in output
assert Q(25000)*Q(105,100)+5000 == 31250 and Q(30000)*Q(105,100)==31500
reverse = project(return_scenarios=base["return_scenarios"][::-1])[0]
for a,b in zip(base["results"],reversed(reverse["results"]),strict=True):
    assert all(a[k]==b[k] for k in ["annual_return","target_year","ending_balance","outcome"])
for n in [0,1,100,101,True]:
    assert bool(project(maximum_years=n)[0]["errors"]) == (type(n)!=int or not 1<=n<=100)
for n in [0,1000,1001]:
    assert bool(project(return_scenarios=[D(0)]*n)[0]["errors"]) == (n>1000)
mixed = [D(0),D("-0.99"),D(-1),D("-1.1"),D("NaN"),D("sNaN"),D("Infinity"),
         D("-Infinity"),None,True,5,"0.05",D("1e-101"),D("1e101"),D("9"*101),D(5)]
s = project(return_scenarios=mixed)[0]
assert [a["scenario_number"] for a in s["results"]]==[1,2,16]
assert [a["target_year"] for a in s["results"]]==[15,None,1]
assert s["rejected_scenarios"]==13
assert project(initial_investment=D(0))[0]["errors"]
edge,printed = project(initial_investment=D("99999.999"),annual_contribution=D(0),
                       maximum_years=1,return_scenarios=[D(0)])
assert edge["target_not_reached_scenarios"]==1 and "$100,000.00" in printed
rate = D("0."+"9"*29)
edge = project(initial_investment=D(1),annual_contribution=D(0),target_balance=D(2),
               return_scenarios=[rate])[0]
assert edge["results"][0]["target_year"]==1 and Q(rate)+1==2-Q(1,10**29)
print("PASS four exact first-crossing checks, timing, ordering, context, limits, rejections and rounding",flush=True)

lesson = second.read_text(encoding="utf-8")
code = second.parent / "code"
lab = code / "section_2_08.py"
assert re.findall(pattern,lesson,re.S)==[lab.read_text(encoding="utf-8").rstrip()]
actual = subprocess.check_output([sys.executable,"-B",lab],text=True)
assert chr(10)+actual+chr(96)*3 in lesson
sys.path.insert(0,str(code))
from section_2_08 import cash_flow_balance, equation, scale, residual, normalized_residual, solve_one

assert solve_one(5,10)==solve_one(-35,-70)==("unique",2)
roots = [x for x in range(-10,11) if x*(x-2)==4*(x-2)]
assert roots == [2,4] and [x for x in roots if residual((1,0,4),x,0)==0] == [4]
assert cash_flow_balance(8,50,40,360)==0
assert cash_flow_balance(12,"0.1","0.05","1.15")==0
row = equation(2,3,13)
for k in [1,Q(1,1000),-7]:
    changed = scale(row,k)
    assert residual(changed,0,0)==-13*k and normalized_residual(changed,0,0)==1
assert solve_one(0,0)==("all",None) and solve_one(0,1)==("none",None)
eps = Q(1,10**10)
assert abs(residual((eps,0,eps),0,0)) < Q(1,10**8) and solve_one(eps,eps)[1]==1
near = equation(1,1+eps,2+eps)
assert residual(near,1,1)==0 and residual(near,2,0)==-eps
assert normalized_residual(near,2,0)==eps/(4+eps)
assert residual((1,1+eps,2),2,0)==0 and residual((1,1,2),2,0)==0
print("PASS lab source and output, six exercises, units and nearly parallel equations",flush=True)
subprocess.run([sys.executable,"-B",code/"check_section_2_08.py"],check=True)
