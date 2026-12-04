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
def run(values):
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
    return [(r["target_year"],r["ending_balance"]) for r in env["results"]]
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
for day,inputs,order,expected in [(first,old,"AB",old_rows),(first,old[::-1],"BA",old_rows),
                                  (second,new[::-1],"BA",new_rows),(first,old,"AB",old_rows)]:
    out=run_identified_batch(inputs,day,run)
    assert [k for k,_ in out]==list(order) and dict(out)==expected
    print(day,order,out)
assert len(calls)==8
