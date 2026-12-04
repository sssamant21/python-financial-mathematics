"""Invalid JSON container/field shapes must raise ValueError."""
import json, runpy
from pathlib import Path
ctx = runpy.run_path(str(Path(__file__).with_name("review.py")))
rows = ctx["rows"]
bad = [None, 42, {}, "text", [None], [["short"]], [rows[0]+[None]], ["1234567"], [{}]]
for index in (0, 1, 2, 3, 4, 5, 6):
    altered = [r.copy() for r in rows]
    altered[0][index] = []
    bad.append(altered)
for doc in bad:
    try: ctx["verify"](json.dumps(doc))
    except ValueError: continue
    raise AssertionError("invalid shape accepted")
ctx["verify"](json.dumps(rows))
print("16 malformed containers/fields rejected with ValueError; six valid rows accepted")
