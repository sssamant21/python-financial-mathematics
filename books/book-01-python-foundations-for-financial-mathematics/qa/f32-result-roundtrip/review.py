"""Use only local synthetic JSON. Replace only declared Section 2.12 fixture assignments."""
import ast,contextlib,hashlib,io,json,sys,re
from datetime import date
from decimal import Decimal
from pathlib import Path
here=Path(__file__).resolve().parent
book=here.parents[1]
sys.path.insert(0,str(here.parent/"f32-snapshot-batch"))
from batch import run_identified_batch
raw=(here.parent/"f32-json-scenario/fixture.json").read_bytes()
document=next(book.glob("chapter-02/2.12-*.md"))
source=next(f for f in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",document.read_text(),re.S) if "initial_investment =" in f)
calls=[]
def source_rows(values):
    calls.append(True)
    tree=ast.parse(source); seen=set()
    for n in tree.body:
        if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in values:
            name=n.targets[0].id
            n.value=ast.parse(repr(values[name]),mode="eval").body
            seen.add(name)
    assert seen==set(values)
    env={}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(ast.fix_missing_locations(tree),str(document),"exec"),env)
    return env["results"]

def run(values):
    return [(r["target_year"],r["ending_balance"]) for r in source_rows(values)]
def docs(day, contribution):
    base=json.loads(raw)
    return [json.dumps(dict(base,as_of=day.isoformat(),scenario_id=k,target_balance=t,
                annual_contribution=contribution)).encode() for k,t in [("A","130.00"),("B","110.00")]]
first=date(2026,12,3); second=date(2026,12,4)
old=docs(first,"10.00"); new=docs(second,"20.00")
# At -10%, contribution 10 leaves 100 fixed. Contribution 20 gives 110,
# 119, 127.1; zero-rate contribution 20 gives 120 then 140.
old_rows={"A":[(3,130),(None,100)],"B":[(1,110),(None,100)]}
new_rows={"A":[(2,140),(None,Decimal("127.1"))],"B":[(1,120),(1,110)]}
from tempfile import TemporaryDirectory
def key(row):
    return row["as_of"],row["scenario_id"],row["rate"]
expected={}
rows=[]
for day,inputs,truth in ((first,old,old_rows),(second,new[::-1],new_rows)):
    for identity,results in run_identified_batch(inputs,day,run):
        for rate,(year,balance) in zip(("0","-0.1"),results,strict=True):
            rows.append(dict(as_of=day.isoformat(),scenario_id=identity,rate=rate,
                             target_year=year,ending_balance=str(balance)))
    for identity,oracle in truth.items():
        for rate,result in zip(("0","-0.1"),oracle,strict=True):
            expected[day.isoformat(),identity,rate]=result
def verify(raw):
    decoded=json.loads(raw)
    if len(decoded)!=len(expected): raise ValueError("row count")
    seen={}
    for row in decoded:
        k=key(row)
        if k in seen: raise ValueError("duplicate date/ID/rate")
        if type(row["ending_balance"]) is not str: raise ValueError("decimal text required")
        seen[k]=(row["target_year"],Decimal(row["ending_balance"]))
    if seen!=expected: raise ValueError("wrong association or value")
with TemporaryDirectory() as tmp:
    path=Path(tmp)/"rows.json"
    path.write_text(json.dumps(rows[::-1],allow_nan=False))
    verify(path.read_bytes())
    for field,value in (("as_of",second.isoformat()),("scenario_id","B"),("ending_balance","0")):
        changed=[dict(row) for row in rows]; changed[0][field]=value
        try: verify(json.dumps(changed))
        except ValueError: pass
        else: raise AssertionError(("undetected alteration",field))
assert len(calls)==4
print("eight rows recovered by date/ID/rate after reversing file order; three altered exports rejected")
