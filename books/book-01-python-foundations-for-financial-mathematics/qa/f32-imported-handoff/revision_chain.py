"""Verify the selected revision, rather than the last physical row, is carried."""
import json, runpy
from datetime import datetime
from pathlib import Path
ctx=runpy.run_path(str(Path(__file__).with_name("consumer_binding.py")))
h=ctx["h"]
def selected_chain(items):
    previous=None
    prior_time=None
    ids,rates=[],[]
    for raw,receipt in items:
        ident,rate=ctx["consume"](raw,receipt)
        decision=datetime.fromisoformat(receipt["decision_utc"])
        if prior_time is not None and decision<prior_time:
            raise ValueError("decision time regressed")
        prior_time=decision
        base,*versions=json.loads(raw)
        if previous is not None and previous!=base:
            raise ValueError("selected boundary mismatch")
        previous=h["h"]["select"](versions,receipt["cutoff"])
        ids.append(ident)
        rates.append(rate)
    return tuple(ids),ctx["consumer"](rates)

if __name__=="__main__":
    base,early,late=json.loads(ctx["raw"])
    last=dict(late,observation_date="2026-01-08",available_at="2026-01-08T22:00:00Z",close="103")
    for i,row in enumerate((early,late)):
        r=h["receipts"][i]
        for start in (early,late):
            raw=json.dumps([start,last],sort_keys=True).encode()
            cut="2026-01-09T00:00:00Z"
            _,m=h["h"]["p"]["run_pipeline"](raw,cut)
            receipt=dict(r,cutoff=cut,decision_utc=m["decision_utc"],snapshot_sha256=m["input_sha256"],pair_sha256=m["input_sha256"],output_sha256=m["output_sha256"])
            try: ids,value=selected_chain([(ctx["raw"],r),(raw,receipt)])
            except ValueError as exc:
                assert start!=row and str(exc)=="selected boundary mismatch"
            else:
                assert start==row and len(set(ids))==2 and abs(value-0.03)<1e-16
    print("Both cutoffs link 100 to 103 via their selected row; both alternate boundaries rejected.")
