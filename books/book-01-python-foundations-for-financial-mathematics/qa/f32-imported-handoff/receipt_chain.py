"""Supplemental two-row interval policy; replay before using row identity."""
import json, runpy
from pathlib import Path
m = runpy.run_path(str(Path(__file__).with_name("consumer_binding.py")))

def chain(items):
    identities, rates, previous = [], [], None
    for raw, receipt in items:
        identity, rate = m["consume"](raw, receipt)
        rows = json.loads(raw)
        if len(rows) != 2 or (previous is not None and rows[0] != previous):
            raise ValueError("discontinuous or ambiguous interval")
        previous = rows[1]
        identities.append(identity)
        rates.append(rate)
    if not rates:
        raise ValueError("empty chain")
    return tuple(identities), m["consumer"](rates)

if __name__ == "__main__":
    base = json.loads(m["raw"])[0]
    rows = [dict(base, observation_date=f"2026-01-0{day}",close=price,
                 available_at=f"2026-01-0{day}T22:00:00Z")
            for day,price in [(5,"100"),(6,"125"),(7,"100")]]
    def interval(left,right):
        raw = json.dumps([left,right],sort_keys=True).encode()
        cut = "2026-01-08T00:00:00Z"
        _, manifest = m["h"]["h"]["p"]["run_pipeline"](raw,cut)
        return raw,dict(m["receipt"],cutoff=cut,decision_utc=manifest["decision_utc"],
                        snapshot_sha256=manifest["input_sha256"],pair_sha256=manifest["input_sha256"],
                        output_sha256=manifest["output_sha256"])
    a,b = interval(*rows[:2]),interval(*rows[1:])
    expected = tuple(m["consume"](*item)[0] for item in (a,b))
    print("Observed:",chain([a,b]),"exact endpoint return: 0")
    assert expected[0]!=expected[1] and chain([a,b])==(expected,-2.0**-56)  # 100/100 - 1
    for items in ([b,a],[a,a],[a,interval(dict(rows[1],close="124"),rows[2])]):
        try: chain(items)
        except ValueError as exc: assert "discontinuous" in str(exc)
        else: raise AssertionError("accepted broken chain")
    print("100 -> 125 -> 100: ordered receipt identities retained, linked return matches exact binary-input product; reversed, duplicate and revised boundary rejected.")
