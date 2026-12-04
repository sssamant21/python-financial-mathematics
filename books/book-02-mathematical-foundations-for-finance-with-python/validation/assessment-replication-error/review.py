"""Section 21.05 source versus exact two-state replication oracles, Q29–34."""
from fractions import Fraction
from pathlib import Path
import runpy

solve = runpy.run_path(str(Path(__file__).resolve().parents[2] /
                          "chapter-21/code/section_21_05.py"))["solve_2x2"]
basic = solve([[1, 1], [1, 2]], [3, 5])
assert basic["solution"] == (1, 2) and basic["residual"] == (0, 0)
assert sum(p*x for p, x in zip((10, 20), basic["solution"])) == 50
for target in ((2, 4), (2, 5)):
    # Row two is twice row one; consistency requires target[1] == 2*target[0].
    try:
        solve([[1, 1], [2, 2]], target)
    except ValueError as exc:
        assert "singular" in str(exc)
    else:
        raise AssertionError(target)
e = Fraction(1, 2**24)
matrix = [[1, 1], [1, 1+e]]
target = [2, 2+e]
# Subtract equations: e*x2=e, so x1=x2=1. Removing e from
# the second target instead gives x2=0, x1=2.
for rhs, truth in [(target, (1, 1)), ([2, 2], (2, 0))]:
    actual = solve(matrix, rhs)
    assert actual["solution"] == truth and actual["residual"] == (0, 0)
trial = (2, 0)
residual = tuple(sum(a*x for a, x in zip(row, trial))-b for row, b in zip(matrix, target))
assert residual == (0, -e)
assert max(abs(x-1) for x in trial) / max(map(abs,residual)) == 2**24
print("Q29–34: cost 50; both singular systems rejected; residual 2^-24 with unit position error")
