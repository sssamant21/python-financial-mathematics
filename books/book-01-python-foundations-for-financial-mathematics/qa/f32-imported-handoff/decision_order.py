"""Replay contiguous receipts with increasing observations and nondecreasing decisions."""
import json, runpy
from pathlib import Path
m=runpy.run_path(str(Path(__file__).with_name("revision_chain.py")))
ctx=m["ctx"]
rows=json.loads(ctx["raw"])[:2]
third=dict(rows[1],observation_date="2026-01-07",available_at="2026-01-07T22:00:00Z",close="103")
def signed_pair(pair,cut):
    raw=json.dumps(pair,sort_keys=True).encode()
    _,man=ctx["h"]["h"]["p"]["run_pipeline"](raw,cut)
    return raw,dict(ctx["receipt"],cutoff=cut,decision_utc=man["decision_utc"],
        snapshot_sha256=man["input_sha256"],pair_sha256=man["input_sha256"],output_sha256=man["output_sha256"])
first=signed_pair(rows,"2026-01-09T00:00:00Z")
for day in (8,9,10):
    second=signed_pair([rows[1],third],f"2026-01-{day:02}T00:00:00Z")
    try: _,value=m["selected_chain"]([first,second])
    except ValueError as exc: assert day==8 and str(exc)=="decision time regressed"
    else: assert day>=9 and abs(value-.03)<1e-16, (day,value)
print("Earlier decision rejected; equal and later decisions retained the 3% endpoint return.")
