"""Reference checks for Section 3.7."""
from collections.abc import Callable
from fractions import Fraction as F
from itertools import combinations, product
from typing import ParamSpec

from section_3_07 import (q, quadratic, chord_gap, second_differences,
                          discrete_shape, total_cost, profit, best_integer_profit)

P = ParamSpec("P")


def rejects(error: type[Exception], fn: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    assert quadratic(3, 2, 5, 40) == 73
    assert chord_gap(0, 2, "1/2", 1, 0, 0) == 1
    assert chord_gap(0, 2, "1/2", -1, 0, 0) == -1
    assert chord_gap(0, 2, "1/2", 0, 3, 2) == 0
    grid = tuple(F(i, 2) for i in range(-3, 4))
    for x, y, t, a in product(grid, grid, (F(0), F(1, 3), F(1, 2), F(1)), range(-3, 4)):
        assert chord_gap(x, y, t, a, "-5/3", 17) == a*t*(1-t)*(x-y)**2

    # Compare local differences against every chord through two sampled endpoints.
    for length in range(3, 7):
        for seq in product((-1, 0, 1), repeat=length):
            report = discrete_shape(iter(seq))
            gaps = [(k-j)*seq[i] + (j-i)*seq[k] - (k-i)*seq[j]
                    for i, j, k in combinations(range(length), 3)]
            assert report["convex_on_grid"] == (min(gaps) >= 0)
            assert report["concave_on_grid"] == (max(gaps) <= 0)
            assert report["strictly_convex_on_grid"] == (min(gaps) > 0)
            assert report["strictly_concave_on_grid"] == (max(gaps) < 0)

    for step in (F(1, 3), F(1), F(2)):
        points = [i*step for i in range(9)]
        for coeff in range(-3, 4):
            vals = [quadratic(z, coeff, 5, 40) for z in points]
            assert second_differences(vals, inputs=iter(points)) == (2*coeff*step**2,)*7
    for invalid in ([0, 1], [0, 1, 3], [2, 1, 0], [1, 1, 1], [0, 1, 2+F(1, 10**100)]):
        rejects(ValueError, discrete_shape, [0, 1, 3], inputs=invalid)
    for bad in ("123", b"123", {1, 2, 3}, {0: 0, 1: 1, 2: 4}):
        rejects(TypeError, discrete_shape, bad)
        rejects(TypeError, second_differences, [0, 1, 4], inputs=bad)
    assert second_differences([0, 1, 4, 9]) == (F(2), F(2))
    assert discrete_shape(total_cost(i) for i in range(8))["strictly_convex_on_grid"]
    assert discrete_shape(profit(i) for i in range(8))["strictly_concave_on_grid"]
    assert total_cost(0) == 40 and total_cost(3) == 73
    assert profit(4) == 8 and profit(5) == 10 and profit(6) == 8
    for cap in range(101):
        gains = [25*n - (2*n*n + 5*n + 40) for n in range(cap+1)]
        result = best_integer_profit(cap)
        assert result["maximum"] == max(gains)
        assert result["quantities"] == tuple(i for i, g in enumerate(gains) if g == max(gains))
    assert best_integer_profit(10**100) == {"maximum": F(10), "quantities": (5,)}
    assert second_differences([2, 5, 10, 17, 26]) == (F(2),)*3
    assert quadratic(1, -4, 8, -1) == 3
    assert max(15*n-(n*n+3*n+20) for n in range(5)) == 12
    assert quadratic(6, -1, 12, -20) == 16
    assert chord_gap(0, 4, "1/2", 1, 0, 0) == 4
    for weight in ("-1/2", "3/2"):
        rejects(ValueError, chord_gap, 0, 2, weight, 1, 0, 0)
    rejects(ValueError, second_differences, [1, 2])
    for fn in (total_cost, profit, best_integer_profit):
        rejects(ValueError, fn, -1)
        rejects(ValueError, fn, "1/2")
    rejects(TypeError, q, True)
    rejects(TypeError, q, 0.1)
    print("PASS: Section 3.7 reference checks")


if __name__ == "__main__":
    run()
