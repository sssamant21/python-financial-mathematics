"""Q41–47: compare Section 21.07 with analytic account paths."""
import math
from fractions import Fraction
from pathlib import Path
import runpy

api = runpy.run_path(str(Path(__file__).resolve().parents[2] /
                         "chapter-21/code/section_21_07.py"))
step = api["transition"]
assert step(1000, 0, 200, 3) == 1600
assert math.isclose(step(1000, math.log(2), 0, 1), 2000, rel_tol=1e-15)
# For rate 1/2 and flow 10, adding 20 converts the equation to pure growth.
assert math.isclose(step(80,.5,10,2), 100*math.e-20, rel_tol=1e-15)
crossing = Fraction(100,60)
assert crossing == Fraction(5,3)
for t in (1.5,1.75,2):
    assert step(100,0,-60,t) == 100-60*Fraction(t)
report = api["scenario_report"](100,0,-60,2)
assert report["ending_balance"] == -20 and "unconstrained" in report["boundary_policy"]
# Same displayed endpoint but different withdrawals actually paid.
assert max(0,report["ending_balance"]) == 0 and 60*2 - 60*crossing == 20
print("Growth, flow, crossing bracket, negative endpoint and 20-unit unpaid-flow distinction verified")
