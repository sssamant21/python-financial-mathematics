"""Independent analytic reference checks for Book 02 Section 18.9."""

import math
from collections.abc import Callable
from typing import Any
from fractions import Fraction as Q
from decimal import Decimal as D, localcontext
from section_18_09 import Result, zero_coupon_derivative, one_period_npv_derivative

if not __debug__:
    raise RuntimeError("run with assertions enabled")
from section_18_09 import assessment, solve, finite, zero_coupon, one_period_npv


def near(a: float, b: float, tol: float = 1e-9) -> None:
    assert math.isclose(a, b, rel_tol=1e-10, abs_tol=tol), (a, b)


def rejects(exc: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def check_bound(result: Result, target: Q) -> None:
    lo, hi = map(Q, result["bracket"])
    x = Q(result["root"])
    assert lo <= target <= hi
    assert abs(x - target) <= max(x - lo, hi - x) <= Q(result["error_bound"])
    assert hi - lo <= Q(result["width"])
    assert result["iterations"] == len(result["trace"])


def financial(result: Result, bond: bool) -> None:
    with localcontext() as ctx:
        ctx.prec = 100
        target = (D(10) / 9).sqrt() - 1 if bond else D("0.1")
        check_bound(result, Q(target))
        for x, residual in [
            (row["proposal"], row["residual"]) for row in result["trace"]
        ] + [(result["root"], result["residual"])]:
            g = 1 + D(x)
            value = (1000 - 900 * g * g) / (g * g) if bond else (1100 - 1000 * g) / g
            assert residual == float(value)
        for rate in (-0.5, 0.0, 0.05, 0.1, 0.2, 1e155):
            g = 1 + D(rate)
            if bond:
                assert zero_coupon_derivative(rate) == float(-D(2000) / g**3)
            else:
                assert one_period_npv_derivative(rate) == float(-D(1100) / g**2)


def boundaries() -> None:
    def zero(x: float) -> float:
        return 0.0

    last = solve(lambda x: x - 1, zero, 0, 4, 1e-15, 0, 1)
    assert (
        last["status"] == "exact_root" and last["iterations"] == 1 and last["root"] == 1
    )
    a = 1.0
    b = math.nextafter(a, 2.0)
    target = (Q(a) + Q(b)) / 2
    for tol, status in [(1e-12, "converged"), (1e-20, "stagnation")]:
        result = solve(lambda x: float(Q(x) - target), zero, a, b, tol, 0, 5)
        assert result["status"] == status and result["error_bound"] == b - a
        check_bound(result, target)
    for i in range(1, 66):
        target = Q(i, 67)
        for scale in (2.0**-400, 1.0, 2.0**400):

            def objective(x: float) -> float:
                return float((Q(x) - target) * Q(scale))

            for budget in (1, 100):
                r = solve(objective, zero, 0.0, 1.0, 1e-12, 0.0, budget)
                assert r["status"] == ("max_iter" if budget == 1 else "converged")
                check_bound(r, target)

    def npv(x: float) -> float:
        g = Q(1) + Q(x)
        return float(-100 + 230 / g - 132 / g**2)

    for lo, hi, root in [(0.0, 0.15, Q(1, 10)), (0.15, 0.3, Q(1, 5))]:
        check_bound(solve(npv, zero, lo, hi), root)
    rejects(ValueError, solve, npv, zero, 0.0, 0.3)
    for fn in (
        zero_coupon,
        one_period_npv,
        zero_coupon_derivative,
        one_period_npv_derivative,
    ):
        rejects(ValueError, fn, -1.0)
    rejects(ValueError, solve, lambda x: x * x - 2, lambda x: math.nan, 1.0, 2.0)


def run() -> None:
    boundaries()
    a = assessment()
    financial(a["zero_coupon"], True)
    financial(a["one_period_npv"], False)
    for result, expected in (
        (a["zero_coupon"], math.sqrt(10 / 9) - 1),
        (a["one_period_npv"], 0.1),
    ):
        assert result["status"] in ("converged", "exact_root")
        near(result["root"], expected)
        lo, hi = result["bracket"]
        assert lo - 1e-12 <= expected <= hi + 1e-12
        assert result["width"] <= result["tolerances"]["atol"] + result["tolerances"][
            "rtol"
        ] * max(abs(lo), abs(hi))
        assert result["function_evaluations"] >= 2
        assert result["iterations"] == len(result["trace"])
        assert result["newton_steps"] + result["bisection_steps"] == len(
            result["trace"]
        )
        assert result["runtime_certified"] is False
    near(zero_coupon(0), 100)
    near(zero_coupon(0.2), 1000 / 1.44 - 900)
    near(one_period_npv(0.1), 0)
    endpoint = solve(lambda x: x - 1, lambda x: 1, 1, 2)
    assert endpoint["status"] == "endpoint_root"
    fallback = solve(lambda x: x * x - 2, lambda x: 0, 1, 2)
    assert fallback["bisection_steps"] > 0
    near(fallback["root"], math.sqrt(2))
    exhausted = solve(lambda x: x * x - 2, lambda x: 0, 1, 2, 1e-16, 0, 1)
    assert exhausted["status"] == "max_iter"
    x = 1.0
    y = math.nextafter(x, 2.0)
    stagnated = solve(lambda z: -1 if z == x else 1, lambda z: 0, x, y, 1e-20, 0, 5)
    assert stagnated["status"] == "stagnation"
    rejects(ValueError, solve, lambda x: x * x + 1, lambda x: 2 * x, -1, 1)
    rejects(ValueError, solve, lambda x: float("nan"), lambda x: 1, -1, 1)
    rejects(ValueError, solve, lambda x: x, lambda x: 1, 2, 1)
    rejects(ValueError, solve, lambda x: x, lambda x: 1, -1, 1, 0)
    rejects(TypeError, finite, True, "value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 18.9 independent analytic reference checks")


if __name__ == "__main__":
    run()
