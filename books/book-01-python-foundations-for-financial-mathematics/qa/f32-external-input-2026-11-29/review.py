from adapter import adapt
from datetime import date
from fractions import Fraction as F
from pathlib import Path
import ast, contextlib, io, re, hashlib
from decimal import Decimal
p=Path(__file__).resolve().parents[2]/"chapter-02/2.12-chapter-project-investment-scenario-analyzer.md"
raw=p.read_bytes()
print("source SHA256",hashlib.sha256(raw).hexdigest())
fixture=dict(initial_investment="25000.00",annual_contribution="5000.00",target_balance="100000.00",return_scenarios=["0.03","0.05","0.07","0.09"],maximum_years=20,currency="USD",basis="annual_effective_decimal",as_of="2026-11-29",source="fixture-1")
day=date(2026,11,29)
count=0
def run(record):
    global count
    vals=adapt(record,day)
    tree=ast.parse(re.findall(r"```python\n(.*?)```",raw.decode(),re.S)[0])
    for node in tree.body:
        if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in vals:
            node.value=ast.parse(repr(vals[node.targets[0].id]),mode="eval").body
    ast.fix_missing_locations(tree)
    env={"Decimal":Decimal}
    with contextlib.redirect_stdout(io.StringIO()):exec(compile(tree,str(p),"exec"),env)
    assert not env["errors"]
    for row,r in zip(env["results"],vals["return_scenarios"],strict=True):
        b=F(record["initial_investment"]); c=F(record["annual_contribution"]); t=F(record["target_balance"])
        n=0
        while b<t and n<record["maximum_years"]:
            b=b*(1+F(r))+c;n+=1
        assert row["target_year"]==(n if b>=t else None)
        assert abs(F(row["ending_balance"])-b)<=max(abs(b),1)*F(1,10**25)
        count+=1
run(fixture)
run(dict(fixture,initial_investment="100.00",target_balance="100.00",return_scenarios=["0.00"]))
run(dict(fixture,initial_investment="99.99",target_balance="100.00",annual_contribution="0.00",return_scenarios=["0","-0.25"],maximum_years=1))
for k,v in [("initial_investment",25000.0),("target_balance","1e5"),("annual_contribution"," 5"),("initial_investment","１２"),("initial_investment","1234567890"),("target_balance","1.001"),("return_scenarios",["NaN"]),("return_scenarios",["-1"]),("return_scenarios",["1.000001"]),("return_scenarios",[]),("return_scenarios",["0"]*21),("currency","EUR"),("basis","percent"),("as_of","2026-11-28"),("as_of","2026-11-30"),("source",""),("source",None),("maximum_years",True),("maximum_years",21),("annual_contribution","-1"),("initial_investment","0")]:
    try:adapt(dict(fixture,**{k:v}),day)
    except ValueError:print("PASS reject",k,repr(v));count+=1
    else:raise AssertionError((k,v))
for key in fixture:
    try:adapt({k:v for k,v in fixture.items() if k!=key},day)
    except ValueError:count+=1
    else:raise AssertionError(key)
print("PASS total",count)
