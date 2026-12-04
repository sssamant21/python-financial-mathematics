"""Require finite ASCII decimal text; reject coercions and malformed inputs uniformly."""
import json
import runpy
from pathlib import Path

ctx = runpy.run_path(str(Path(__file__).with_name("review.py")))
for value in ("1_30", " 130 ", "１３０", "bad", "", "NaN", "sNaN", "Infinity", 130):
    rows = [r.copy() for r in ctx["rows"]]
    rows[0][5] = value
    try:
        ctx["verify"](json.dumps(rows))
    except ValueError:
        continue
    raise AssertionError(f"accepted {value!r}")
print("Nine invalid money encodings rejected uniformly")
