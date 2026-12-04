"""Use only local synthetic JSON. Replace only declared Section 2.12 fixture assignments."""
import ast,contextlib,hashlib,io,json,sys,re
from datetime import date
from decimal import Decimal
from pathlib import Path
here=Path(__file__).resolve().parent
book=here.parents[1]
sys.path.insert(0,str(here.parent/"f32-external-input-2026-11-29"))
from adapter import adapt
if "--baseline" in sys.argv:
    def decode(raw): return json.loads(raw)
else:
    from fixture_reader import decode
raw=(here/"fixture.json").read_bytes()
document=next(book.glob("chapter-02/2.12-*.md"))
source=next(f for f in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",document.read_text(),re.S) if "initial_investment =" in f)
values=adapt(decode(raw),date(2026,12,3))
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
# Year-end payments: at zero rate balances are 110,120,130.
# At -10%, 100*0.9+10=100, so 100 remains the fixed point.
assert not env["errors"]
assert [(r["target_year"],r["ending_balance"]) for r in env["results"]]==[(3,Decimal(130)),(None,Decimal(100))]
print("fence SHA256:",hashlib.sha256(source.encode()).hexdigest(),"two source rows match independent oracles",flush=True)
for field in (b'"annual_contribution":"0.00"',b'"currency":"EUR"',br'"\u0063urrency":"EUR"'):
    ambiguous=raw.replace(b"{",b"{"+field+b",",1)
    try: adapt(decode(ambiguous),date(2026,12,3))
    except ValueError as exc: assert "duplicate" in str(exc)
    else: raise AssertionError("ambiguous serialized field accepted: "+repr(field))
print("three ambiguous documents rejected before adapter or scenario execution")
