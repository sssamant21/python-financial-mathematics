"""A single snapshot cannot assign two inputs to the same scenario ID."""
import runpy
from pathlib import Path
h = runpy.run_path(str(Path(__file__).with_name("review.py")))
a,b = h["ctx"]["inputs"]
changed = dict(a, annual_contribution="999.00")
for rows in ([a,b,a], [a,b,changed], [changed,b,a]):
    try: h["build_index"](rows)
    except ValueError: continue
    raise AssertionError("duplicate silently overwrote scenario input")
assert h["build_index"]([b,a]) == {"A":a,"B":b}
print("Identical and conflicting duplicates rejected in either conflict order; unique inputs preserved")
