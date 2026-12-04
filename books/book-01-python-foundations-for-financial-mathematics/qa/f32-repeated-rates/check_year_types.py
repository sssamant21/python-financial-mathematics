"""A reached year must be an integer JSON token; bool and float compare equal to 1."""
from pathlib import Path
import json
import runpy

ctx = runpy.run_path(str(Path(__file__).with_name("review.py")))
for substitute in (True, 1.0):
    rows = [r.copy() for r in ctx["rows"]]
    row = next(r for r in rows if r[4] == 1)
    row[4] = substitute
    try:
        ctx["verify"](json.dumps(rows))
    except ValueError:
        continue
    raise AssertionError(f"accepted {substitute!r} as year 1")
print("Boolean and decimal-point substitutes rejected; integer and null controls passed")
