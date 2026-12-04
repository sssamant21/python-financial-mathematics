"""Consumer index labels must match the record they resolve, even at equal rates."""
import runpy
from pathlib import Path
h = runpy.run_path(str(Path(__file__).with_name("review.py")))
inputs=h["inputs"]
a,b=inputs["A"],inputs["B"]
for record in (b,dict(a,as_of="1999-01-01")):
    try:
        h["resolve"]({"A":record},a["as_of"],"A",0,a["return_scenarios"][0])
    except ValueError:
        continue
    raise AssertionError("consumer accepted mismatched source record")
assert h["resolve"](inputs,a["as_of"],"A",0,a["return_scenarios"][0]) == a
print("Same-date wrong identity and stale-date right identity rejected; correct pairing accepted")
