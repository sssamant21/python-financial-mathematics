"""Carry verified, reordered Section 2.12 JSON results into the Section 10.10 listing."""
from copy import deepcopy
import json, math, re, runpy
from pathlib import Path

qa = Path(__file__).resolve().parents[1]
ctx = runpy.run_path(str(qa/"f32-repeated-rates/review.py"))
payload = json.dumps(ctx["rows"][::-1]).encode()
ctx["verify"](payload)
document = next(qa.parent.glob("chapter-10/10.10-*.md"))
source, = [s for s in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",document.read_text(),re.S) if "def value_at(" in s]
env = {"__name__":"source_handoff"}
exec(compile(source,str(document),"exec"),env)
# Continue each scenario for one more year with a 10-unit end-of-year deposit.
# Positive cases: 130+10 or 110+10. At -10%, 100*.9+10 stays 100.
expected = {"A":[140,100,140], "B":[120,100,120]}
for day,identity,slot,rate,year,balance,outcome in json.loads(payload):
    # Explicit text-to-binary64 bridge; section 10.10 has no scenario schema.
    got = env["fv"]([(0,float(balance)),(1,10)],float(rate),1)
    assert math.isclose(got,expected[identity][slot],rel_tol=0,abs_tol=1e-12)
print("Six reordered Section 2.12 rows continued through Section 10.10")

def stop_period(year, record):
    if year is not None:
        return year  # already validated by the result importer; zero is a hit
    horizon = record.get("maximum_years")
    if type(horizon) is not int or not 1 <= horizon <= 20:
        raise ValueError("missing or invalid validated scenario horizon")
    return horizon

def resolve(inputs, day, identity, slot, rate):
    record = inputs.get(identity)
    if record is None or record.get("scenario_id") != identity or record.get("as_of") != day:
        raise ValueError("scenario identity/date mismatch at handoff")
    rates = record["return_scenarios"]
    if type(slot) is not int or not 0 <= slot < len(rates) or rates[slot] != rate:
        raise ValueError("scenario rate slot mismatch at handoff")
    return deepcopy(record)

# Recover horizon only for an exhausted scenario, from its identified input.
def build_index(records):
    index = {}
    for record in records:
        identity = record["scenario_id"]
        if identity in index:
            raise ValueError(f"duplicate scenario ID: {identity}")
        index[identity] = deepcopy(record)
    return index

inputs = build_index(ctx["inputs"])
for day, identity, slot, rate, year, balance, _ in json.loads(payload):
    record = resolve(inputs, day, identity, slot, rate)
    stop = stop_period(year,record)
    assert stop == (1 if identity == "B" and slot != 1 else 3)
    flows = [(0,float(record["initial_investment"]))] + [
        (k,float(record["annual_contribution"])) for k in range(1,stop+1)]
    assert math.isclose(env["fv"](flows,float(rate),stop),float(balance),abs_tol=1e-12,rel_tol=0)
    # Use a distinct 25-unit continuation deposit to expose a duplicate/missing deposit.
    combined = env["fv"](flows+[(stop+1,25)],float(rate),stop+1)
    assert math.isclose(combined,expected[identity][slot]+15,abs_tol=1e-12,rel_tol=0)
print("Six absolute timelines agree at the stop and following deposit")
