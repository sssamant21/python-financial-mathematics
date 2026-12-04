"""Local wire format: at most 128 characters and absolute written exponent <= 64."""
import json
from pathlib import Path
import runpy
ctx = runpy.run_path(str(Path(__file__).with_name("review.py")))
def trial(text):
    rows = [row.copy() for row in ctx["rows"]]
    rows[0][5] = text
    ctx["verify"](json.dumps(rows))
# All strings below denote exactly 130: a value mismatch cannot mask rejection.
for ok in ("130." + "0"*124, "0." + "0"*61 + "130E64", "130" + "0"*64 + "E-64"):
    trial(ok)
for bad in ("130." + "0"*125, "0." + "0"*62 + "130E65", "130" + "0"*65 + "E-65"):
    try:
        trial(bad)
    except ValueError:
        continue
    raise AssertionError("accepted out-of-policy money text: " + bad)
print("Length 128 and exponents ±64 passed; 129 and ±65 rejected")
