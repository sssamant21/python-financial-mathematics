"""Run from a trusted checkout under Python 3.12 with assertions enabled."""
import ast
import re
import subprocess
import sys
from contextlib import redirect_stdout
from decimal import Decimal as D
from fractions import Fraction as Q
from io import StringIO
from pathlib import Path

root = Path(__file__).resolve().parents[5]
book = root / "books/book-01-python-foundations-for-financial-mathematics/"
first = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.13-exercises-and-applied-problems.md").read_text(encoding="utf-8")
answers = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/solutions/2.13-solutions-and-reference-implementations.md").read_text(encoding="utf-8")
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-02/2.09-chapter-project-break-even-and-formula-rearrangement-analyzer.md"
project = next((book/"chapter-02").glob("2.12-*.md")).read_text(encoding="utf-8")
pattern = chr(96)*3 + 'python\n(.*?)\n' + chr(96)*3
blocks = [""] + re.findall(pattern, answers, re.S)
assert len(blocks)==44
for source, prefix in [(first,r"^### Exercise "), (answers.split("## Reference-Solution Principles")[0],r"^#{2,3} (?:Solution )?")]:
    assert list(map(int,re.findall(prefix+r"2\.13\.(\d+) —",source,re.M)))==list(range(1,61))


def run(code, env=None):
    if env is None:
        env = {}
    with redirect_stdout(StringIO()) as out:
        exec(code,env)
    env["output"] = out.getvalue().splitlines()
    return env


example = re.findall(pattern,first,re.S)[0]
assert run(example)["output"]==["Finite decimal return"]
for bad in ["None",'"0.06"','Decimal("NaN")']:
    assert not run(example.replace('Decimal("0.06")',bad))["output"]
s = [{}]+[run(b) for b in blocks[1:43]]
for i,key,expected in [(1,"target_reached",False),(2,"is_negative",True),(3,"is_valid",True),
                       (4,"passes_screen",True),(5,"valid_relationship",True),(6,"supported",True),
                       (8,"classification","positive"),(9,"classification","Moderate liquidity"),
                       (11,"balance",12500),(14,"classification","Above target"),(15,"passes_screen",True),
                       (16,"status","Target already funded"),(17,"balance",22500),(20,"first_year",6),
                       (21,"first_year",23),(22,"total",500),(23,"positive",3),(27,"period",20),
                       (29,"period",12),(31,"target_year",16),(32,"processed",3),(33,"rejected",2),
                       (34,"target_year",16),(35,"finite_rates",[True,False,False,False]),
                       (38,"output",["4 2 1 2 1 1"]),(41,"internal_reached",False),(41,"business_reached",True)]:
    assert s[i][key]==expected,(i,key)
assert s[7]["output"]==["Finite decimal return"]
for v,label in [("0.49","Low"),("0.5","Moderate"),("1.0","High")]:
    assert run(blocks[9].replace('0.75',v))["classification"].startswith(label)
assert s[10]["output"]==s[18]["output"] and Q(s[10]["balance"])==10000*Q(21,20)**10
assert s[13]["supported_logical"]==s[13]["supported_chained"]==True
assert s[19]["output"][-1]=="5 23,814.08 24,366.64"
assert s[40]["output"]==["23,814.08 24,366.64"]
assert s[25]["output"]==list(map(str,range(1,16))) and len(s[26]["output"])==11
assert s[28]["output"]==s[30]["output"] and len(s[30]["output"])==15
assert run(blocks[34].replace("= 25","= 15"))["output"]==["Target not reached within model horizon."]
assert s[42]["results"][-1][1]==5
for n,opening,pct,goal,year in [(21,25000,5,75000,23),(31,20000,6,50000,16)]:
    f=Q(100+pct,100)
    assert opening*f**(year-1)<goal<=opening*f**year
    assert str(s[n]["balance"]) in answers
for rate,flows,got in [(D(".08"),[5000,6000,7000],s[24]["total_pv"])]+[(r,[10000,12000,15000],v) for r,v in s[39]["results"]]:
    pv=sum(c/(1+Q(rate))**t for t,c in enumerate(flows,1))
    assert abs(Q(got)-pv)<Q(1,10**20) and f"${got:,.2f}" in answers
assert all(str(a) in answers for a in s[24]["present_values"])
print("PASS 60 exercise-answer IDs, short circuit, companion blocks 1-42, four present values, timing and boundaries",flush=True)


def analyzer(inputs):
    tree=ast.parse(re.findall(pattern,project,re.S)[0])
    fields=["initial_investment","annual_contribution","target_balance","maximum_years","return_scenarios"]
    tree.body=[n for n in tree.body if not (isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in fields)]
    env=run(compile(tree,"analyzer","exec"),{k:inputs[k] for k in fields})
    return run(blocks[43],env)


for label,inputs,years,earliest in [(39,s[36],[8],[1]),(40,{**s[36],**s[37]},[9,8,8,7],[4]),(59,s[12],[16,14,12,10],[4])]:
    report=analyzer(inputs)
    assert [x["target_year"] for x in report["results"]]==years
    assert report["earliest_scenarios"]==earliest
    assert report["rejected_scenarios"]==(2 if label==59 else 0)
    for x in report["results"]:
        r=Q(x["annual_return"])
        def value(t):
            return Q(inputs["initial_investment"])*(1+r)**t+6000*((1+r)**t-1)/r
        y=x["target_year"]
        assert all(value(t)<inputs["target_balance"] for t in range(y))
        assert value(y)>=inputs["target_balance"] and abs(value(y)-Q(x["ending_balance"]))<Q(1,10**19)
        assert f'${x["ending_balance"]:,.2f}' in answers
assert analyzer({**s[36],"return_scenarios":s[37]["return_scenarios"]+[D(".08")]})["earliest_scenarios"]==[4,5]
print("PASS block 43 with exercises 39, 40, 45 and 59, including ties",flush=True)
subprocess.run([sys.executable,"-B","qa/book1-audit/test_ch02_report.py"],cwd=book,check=True)

code = second.parent/"code"
sys.path.insert(0,str(code))
from section_2_09 import model, profit, solve_quantity, minimum_quantity, solve_price
actual=subprocess.check_output([sys.executable,"-B",code/"section_2_09.py"],text=True)
assert chr(10)+actual+chr(96)*3 in second.read_text(encoding="utf-8")
for p,v,f,target in [(25,15,1200,255),(40,28,960,125),(5,8,10,-16),(5,5,50,-50),(5,5,50,0)]:
    product=model(price=p,variable_cost=v,fixed_cost=f)
    for k in [Q(1,100),1,100]:
        changed=model(price=k*p,variable_cost=k*v,fixed_cost=k*f)
        for t in [0,target]:
            hits=[q for q in range(301) if p*q-v*q-f==t]
            passing=[q for q in range(301) if p*q-v*q-f>=t]
            result=solve_quantity(changed,k*t,whole_units=True)
            minimum=minimum_quantity(changed,k*t)
            if hits:
                assert result["kind"]==("all" if len(hits)>1 else "unique")
                if len(hits)==1:
                    assert result["quantity"]==hits[0] and (p-v)*hits[0]-t==f
            else:
                assert result["kind"] in ("none","outside_domain","no_integer_solution")
            assert minimum.get("quantity")==min(passing,default=None)
            if passing:
                assert minimum["profit"]==k*(p*passing[0]-v*passing[0]-f)
m=model(price=25,variable_cost=15,fixed_cost=1200)
assert solve_quantity(m,255)["quantity"]==Q(291,2)
assert solve_quantity(m,255,whole_units=True)["kind"]=="no_integer_solution"
assert profit(m,145)==250 and profit(m,146)==260
assert solve_price(quantity=150,variable_cost=15,fixed_cost=1200,target_profit=300)["price"]==25
print("PASS printed lab output, six exercises and independent whole-unit search for 30 cases",flush=True)
subprocess.run([sys.executable,"-B",code/"check_section_2_09.py"],check=True)
