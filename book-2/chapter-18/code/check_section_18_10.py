"""Independent analytical reference checks for Book 02 Section 18.10."""

import math
from fractions import Fraction as Q
from collections.abc import Callable
from typing import Any
from section_18_09 import solve
from section_18_07 import trapezoid, forward_difference

if not __debug__:
    raise RuntimeError("run with assertions enabled")
from section_18_10 import (
    assessment,
    finite,
    zero_price,
    npv,
    bisect,
    interpolate,
    central_derivative,
    simpson,
)


def near(a: float, b: float, tol: float = 1e-9) -> None:
    assert math.isclose(a, b, rel_tol=1e-9, abs_tol=tol), (a, b)


def rejects(exc: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def controls() -> None:
    exact = bisect(lambda x: x - 1, 0, 4, max_iter=1)
    assert exact["iterations"] == 1 and exact["status"] == "exact_root"
    assert exact["evaluations"] == 4 and exact["root"] == 1
    exhausted = bisect(lambda x: x * x - 2, 1, 2, max_iter=1)
    assert exhausted["status"] == "max_iter" and exhausted["iterations"] == 1
    assert exhausted["bracket"] == (1.0, 1.5) and exhausted["residual"] == 1.25**2 - 2
    a, b = 1.0, math.nextafter(1.0, 2.0)
    target = (Q(a) + Q(b)) / 2
    for tol, status in [(1e-12, "converged"), (1e-20, "stagnation")]:
        r = bisect(lambda x: float(Q(x) - target), a, b, tol)
        assert r["status"] == status and r["error_bound"] == b - a
    rejects(ValueError, bisect, lambda x: math.nan, 0, 1)
    rejects(ValueError, bisect, lambda x: npv(x, (-100, 230, -132)), 0, 0.3)
    fallback = solve(lambda x: x * x - 2, lambda x: 0, 1.0, 2.0)
    assert fallback["newton_steps"] == 0 and fallback["bisection_steps"] > 0
    assert fallback["status"] == "converged"
    near(fallback["root"], math.sqrt(2))
    for power in range(165, 301, 5):
        rate = 10.0**power
        ref = Q(1e300) / (1 + Q(rate)) ** 2
        assert math.isclose(
            zero_price(rate, 1e300, 2), float(ref), rel_tol=1e-14, abs_tol=0
        )
    rejects(ValueError, zero_price, 1e200)
    for knot, value in [(1.0, 0.04), (3.0, 0.05)]:
        assert interpolate(1, 0.04, 3, 0.05, knot) == value
    near(trapezoid(lambda x: x, 0, 2, 1), 2)
    near(forward_difference(lambda x: x * x, 2, 0.01), 4.01)


def run() -> None:
    controls()
    a = assessment()
    near(a["yield_reference"], math.sqrt(10 / 9) - 1)
    y = a["yield_solution"]
    assert y["status"] in ("converged", "exact_root")
    near(y["root"], math.sqrt(10 / 9) - 1)
    lo, hi = map(Q, y["bracket"])
    assert 9 * (1 + lo) ** 2 <= 10 <= 9 * (1 + hi) ** 2
    roots = a["multiple_irr_solutions"]
    for root, true in zip(roots, (Q(1, 10), Q(1, 5)), strict=True):
        left, right = map(Q, root["bracket"])
        assert root["status"] == "converged" and left <= true <= right
        assert abs(Q(root["root"]) - true) <= Q(root["error_bound"])
    for row, rate in zip(a["required_return_npvs"], (0.05, 0.15, 0.25), strict=True):
        assert row["required_return"] == rate
        x = Q(rate)
        assert row["npv"] == float(-(10 * x - 1) * (10 * x - 2) / (1 + x) ** 2)
    near(roots[0]["root"], 0.1)
    near(roots[1]["root"], 0.2)
    near(npv(0, (-100, 230, -132)), -2)
    near(npv(0.1, (-100, 230, -132)), 0)
    near(npv(0.2, (-100, 230, -132)), 0)
    near(a["rate_interpolation"], 0.045)
    near(a["discount_interpolation"], (1 / 1.04 + 1 / (1.05**3)) / 2)
    near(a["duration_estimate"], 2 / 1.05, tol=1e-7)
    near(a["continuous_pv_reference"], 100 * (-math.expm1(-0.15)) / 0.03)
    near(a["simpson_continuous_pv"], a["continuous_pv_reference"], tol=1e-8)
    near(central_derivative(lambda x: x * x, 2, 0.01), 4)
    near(simpson(lambda x: x**3, 0, 2, 2), 4)
    rejects(ValueError, zero_price, -1)
    rejects(ValueError, npv, -1, (-100, 110))
    rejects(ValueError, bisect, lambda x: x * x + 1, -1, 1)
    rejects(ValueError, interpolate, 1, 2, 1, 3, 1)
    rejects(ValueError, simpson, lambda x: x, 0, 1, 3)
    rejects(TypeError, finite, True, "value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 18.10 independent analytical reference checks")


if __name__ == "__main__":
    run()
