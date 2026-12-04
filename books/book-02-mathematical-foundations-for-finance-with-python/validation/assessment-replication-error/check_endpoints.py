"""Q35–40: endpoint and interior optimality for the two-weight objective."""
import runpy
from pathlib import Path

api = runpy.run_path(str(Path(__file__).resolve().parents[2] /
                         "chapter-21/code/section_21_06.py"))
# Against (2,0), moving t from (1,0) gives 1+2t+2t²;
# swapping coordinates gives the other endpoint. For (.75,.25)
# moving t from the target costs 2t².
for target, best, cost in [((2,0),(1,0),1), ((0,2),(0,1),1),
                           ((.75,.25),(.75,.25),0)]:
    result = api["solve"](*target, tolerance=0)
    assert result["weights"] == best and result["objective"] == cost
    for w in (0,.25,.5,.75,1):
        assert api["diagnostics"](w,1-w,0)["feasible"]
        t = abs(w-best[0])
        expected = cost + 2*t*t + (2*t if cost else 0)
        assert api["objective"](w,1-w,*target) == expected
        assert (expected == cost) == (t == 0)
print("Both boundary optima and interior optimum verified against 15 feasible portfolios")
