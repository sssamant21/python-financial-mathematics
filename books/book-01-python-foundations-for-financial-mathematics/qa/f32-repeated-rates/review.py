"""Local result export check; reuse the previous Section 2.12 listing harness."""
import json
import re
import runpy
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

qa = Path(__file__).resolve().parents[1]
prior = runpy.run_path(str(qa / "f32-result-roundtrip/review.py"))
day = prior["first"]
inputs = [json.loads(raw) for raw in prior["docs"](day, "10.00")]
rates = ["0", "-0.1", "0"]
for item in inputs:
    item["return_scenarios"] = rates
rows = []
for identity, results in prior["run_identified_batch"](
        [json.dumps(x).encode() for x in inputs], day, prior["source_rows"]):
    for slot, (requested, result) in enumerate(zip(rates, results, strict=True)):
        rate = str(result["annual_return"])
        assert Decimal(rate) == Decimal(requested), (slot, requested, rate)
        year, balance = result["target_year"], result["ending_balance"]
        rows.append([day.isoformat(), identity, slot, rate, year, str(balance), result["outcome"]])

# At zero, 100 + 10*n reaches 130/110 in three/one years.
# At -10%, a contribution of 10 restores 100 after every period.
expected = {(day.isoformat(), identity, slot): (rate, year, balance,
            "Target not reached" if year is None else "Target reached within 10 years")
            for identity, year0, goal in [('A', 3, 130), ('B', 1, 110)]
            for slot, (rate, year, balance) in enumerate([
                ('0', year0, goal), ('-0.1', None, 100), ('0', year0, goal)])}

def verify(payload):
    if type(payload) not in (str, bytes) or len(payload) > 65536:
        raise ValueError("result payload exceeds local wire budget or has invalid type")
    if isinstance(payload, str) and len(payload.encode("utf-8")) > 65536:
        raise ValueError("result payload exceeds 65536 UTF-8 bytes")
    if isinstance(payload, bytes):
        payload = payload.decode("utf-8", errors="strict")
    seen = {}
    records = json.loads(payload)
    if type(records) is not list:
        raise ValueError("expected an array of result rows")
    for row in records:
        if type(row) is not list or len(row) != 7:
            raise ValueError("expected a seven-field result row")
        date, identity, slot, rate, year, balance, outcome = row
        if not all(type(x) is str for x in (date, identity, rate, outcome)):
            raise ValueError("invalid result metadata type")
        key = date, identity, slot
        if year is not None and type(year) is not int:
            raise ValueError("target year requires integer or null")
        if type(slot) is not int or key in seen or type(balance) is not str:
            raise ValueError("invalid or duplicate slot, or non-text balance")
        if len(balance) > 128:
            raise ValueError("money text exceeds 128 characters")
        if not re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[Ee][+-]?[0-9]+)?", balance):
            raise ValueError("invalid decimal money text")
        exponent = balance.lower().partition("e")[2]
        if exponent and abs(int(exponent)) > 64:
            raise ValueError("absolute money exponent exceeds 64")
        seen[key] = rate, year, Decimal(balance), outcome
    if seen != expected:
        raise ValueError("incorrect or missing association")

old_keys = {(r[0], r[1], r[3]) for r in rows}
assert len(old_keys) == 4 and len(rows) == 6
print("baseline: date/ID/rate loses two of six result identities")
with TemporaryDirectory() as temp:
    path = Path(temp) / "results.json"
    path.write_text(json.dumps(rows[::-1]))
    verify(path.read_bytes())
for index, value in [(0, 'wrong-date'), (1, 'B'), (2, 2), (2, False), (3, '-0.1'), (6, 'Target not reached')]:
    damaged = [row.copy() for row in rows]
    damaged[0][index] = value
    try:
        verify(json.dumps(damaged))
    except ValueError:
        continue
    raise AssertionError((index, value))
print("six slots reconciled; six malformed associations rejected")
