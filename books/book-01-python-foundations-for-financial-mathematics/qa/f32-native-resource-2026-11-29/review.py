from pathlib import Path
from fractions import Fraction as F
import ast, re, contextlib, io, hashlib
from decimal import Decimal
p=Path(__file__).resolve().parents[2]/"chapter-02/2.12-chapter-project-investment-scenario-analyzer.md"
raw=p.read_bytes(); print("source SHA256",hashlib.sha256(raw).hexdigest())
def run(**kwargs):
    tree=ast.parse(re.findall(r"```python\n(.*?)```",raw.decode(),re.S)[0])
    for n in tree.body:
        if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in kwargs:
            n.value=ast.parse(kwargs[n.targets[0].id],mode="eval").body
    ast.fix_missing_locations(tree); e={}
    with contextlib.redirect_stdout(io.StringIO()):exec(compile(tree,str(p),"exec"),e)
    return e
def rejected(**kw):return bool(run(**kw)["errors"])
def rate_rejected(rate):return run(return_scenarios=f"[Decimal('{rate}')]")["rejected_scenarios"]==1
tests=[
 ("shared exponent",lambda:rejected(initial_investment="Decimal('1e1000000')")),
 ("shared scale",lambda:rejected(annual_contribution="Decimal('0e-1000000')")),
 ("shared digits",lambda:rejected(target_balance="Decimal('1'*101)")),
 ("rate exponent",lambda:rate_rejected("1e1000000")),
 ("rate scale",lambda:rate_rejected("0e-1000000")),
 ("rate digits",lambda:rate_rejected("0."+"1"*101)),
 ("scenario count",lambda:rejected(return_scenarios="[Decimal('0')]*1001")),
 ("unordered scenarios",lambda:rejected(return_scenarios="{Decimal('0')}")),
 ("generator",lambda:rejected(return_scenarios="(Decimal('0') for _ in range(2))")),
 ("empty",lambda:run(return_scenarios="[]")["total_scenarios"]==0),
 ("tuple",lambda:run(return_scenarios="(Decimal('0'),)")["evaluated_scenarios"]==1),
 ("supported count",lambda:run(return_scenarios="[Decimal('0')]*1000",maximum_years="1")["evaluated_scenarios"]==1000),
 ("rational first crossing",lambda:run(return_scenarios="[Decimal('0.05')]")["results"][0]["target_year"]==next(n for n in range(21) if F(25000)*F(105,100)**n+F(5000)*(F(105,100)**n-1)/F(5,100)>=100000))]
fail=0
for name,test in tests:
    try:assert test()
    except Exception as e:print("FAIL",name,type(e).__name__,str(e)[:200]);fail+=1
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
