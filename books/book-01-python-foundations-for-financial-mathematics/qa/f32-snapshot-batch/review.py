"""Use only local synthetic JSON. Replace only declared Section 2.12 fixture assignments."""
import ast,contextlib,hashlib,io,json,sys,re
from datetime import date
from decimal import Decimal
from pathlib import Path
here=Path(__file__).resolve().parent
book=here.parents[1]
from batch import run_batch,adapt,decode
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
def execute(docs):
    if "--baseline" in sys.argv:
        return [run(adapt(decode(raw),date(2026,12,3))) for raw in docs]
    return run_batch(docs,date(2026,12,3),run)
stale=raw.replace(b"2026-12-03",b"2026-12-02")
for docs in ([raw,stale],[stale,raw]):
    calls.clear()
    try: execute(docs)
    except ValueError as exc:
        assert "snapshot mismatch" in str(exc)
        assert not calls,("partial scenario executions",len(calls))
        assert f"document {docs.index(stale)+1}" in str(exc)
    else: raise AssertionError("mixed snapshot accepted")
other=raw.replace(b'"130.00"',b'"110.00"')
assert execute([raw,other])==[[(3,130),(None,100)],[(1,110),(None,100)]]
print("both date orders rejected before execution; four exact-listing rows match hand-derived balances")
