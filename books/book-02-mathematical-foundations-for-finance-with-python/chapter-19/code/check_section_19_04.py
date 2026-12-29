"""Independent analytical reference checks for Book 02 Section 19.4."""

import math
from collections.abc import Callable
from typing import Any
from fractions import Fraction as Q
from decimal import Decimal as D, localcontext
from section_19_04 import account_direction

if not __debug__:
    raise RuntimeError("run with assertions enabled")
from section_19_04 import (
    assessment,
    finite,
    classify_derivative,
    mean_reversion,
    half_life,
    account_equilibrium,
    logistic_equilibria,
    logistic,
    phase_direction,
)


def near(a: float, b: float, rel: float = 1e-11, abs_: float = 1e-10) -> None:
    assert math.isclose(a, b, rel_tol=rel, abs_tol=abs_), (a, b)


def rejects(exc: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def check_boundaries() -> None:
    least = math.ulp(0.0)
    for r in (-2.0, 2.0):
        for u in (-least, least):
            rejects(ValueError, account_equilibrium, r, u)
            assert account_equilibrium(r, 2 * u) == -2 * u / r
        assert account_equilibrium(r, 0) == 0
    rejects(ValueError, account_equilibrium, least, 1.0)
    assert account_direction(0.5, least, 0.0) == "right"
    assert account_direction(0.5, -least, 0.0) == "left"
    for rate in (-1.0, -0.04, -0.125, 0.04, 0.125, 1.0):
        for flow in (-100.0, -1.0, 0.0, 1.0, 100.0):
            true = -Q(flow) / Q(rate)
            center = account_equilibrium(rate, flow)
            assert isinstance(center, float) and center == float(true)
            for point in (
                math.nextafter(center, -math.inf),
                center,
                math.nextafter(center, math.inf),
            ):
                sign = (Q(point) - true) * Q(rate)
                expected = (
                    "right" if sign > 0 else ("left" if sign < 0 else "equilibrium")
                )
                assert account_direction(point, rate, flow) == expected
    with localcontext() as ctx:
        ctx.prec = 120
        for start in (-500.0, 0.0, 1000.0, 1200.0):
            for target in (0.0, 1000.0):
                for k in (0.125, 0.5, 2.0):
                    for time in (0.0, 0.25, 1.0, 5.0):
                        weight = 1 / (D(k) * D(time)).exp()
                        ref = D(start) * weight + D(target) * (1 - weight)
                        value = mean_reversion(start, target, k, time)
                        assert value == float(ref)
                        assert min(start, target) <= value <= max(start, target)
                    near(
                        mean_reversion(start, target, k, half_life(k)),
                        (start + target) / 2,
                    )


def run() -> None:
    check_boundaries()
    a = assessment()
    near(a["mean_reverting_balance"], 1000 + 200 / math.e)
    near(a["mean_reversion_half_life"], math.log(2) / 0.5)
    near(mean_reversion(1200, 1000, 0.5, 0), 1200)
    near(mean_reversion(1000, 1000, 0.5, 2), 1000)
    assert account_equilibrium(0.04, -100) == account_equilibrium(-0.04, 100) == 2500
    assert (
        a["withdrawal_threshold"] == 2500
        and a["withdrawal_threshold_classification"] == "unstable"
    )
    assert a["withdrawal_directions"] == ["left", "right"]
    assert a["logistic_directions"] == a["cubic_directions"] == ["right", "left"]
    assert a["square_directions"] == ["right", "right"]
    assert a["square_derivative_test"] == a["cubic_derivative_test"] == "inconclusive"
    assert [row["derivative"] for row in a["logistic_equilibria"]] == [0.4, -0.4]
    assert account_equilibrium(0, 100) is None
    assert account_equilibrium(0, 0) == "all_states"
    assert classify_derivative(-1) == "locally_asymptotically_stable"
    assert classify_derivative(1) == "unstable"
    assert classify_derivative(0) == "inconclusive"
    eq = logistic_equilibria(0.4, 1000)
    assert [e["state"] for e in eq] == [0, 1000]
    assert [e["classification"] for e in eq] == [
        "unstable",
        "locally_asymptotically_stable",
    ]
    near(a["logistic_balance"], 1000 / (1 + 4 * math.exp(-2)))
    near(logistic(0, 0.4, 1000, 5), 0)
    near(logistic(1000, 0.4, 1000, 5), 1000)
    assert phase_direction(-1) == "left"
    assert phase_direction(1) == "right"
    assert phase_direction(0) == "equilibrium"
    # Independently differentiate mean-reverting exact solution.
    t = 2
    derivative = -0.5 * 200 * math.exp(-0.5 * t)
    near(derivative, 0.5 * (1000 - mean_reversion(1200, 1000, 0.5, t)))
    # Nonhyperbolic phase signs are decisive, not f'(0)=0.
    assert phase_direction(-((-1) ** 3)) == "right"
    assert phase_direction(-((1) ** 3)) == "left"
    assert phase_direction((-1) ** 2) == "right"
    assert phase_direction((1) ** 2) == "right"
    rejects(ValueError, half_life, 0)
    rejects(ValueError, mean_reversion, 1000, 1000, -0.5, 2)
    rejects(ValueError, logistic_equilibria, 0, 1000)
    rejects(ValueError, logistic, -1, 0.4, 1000, 5)
    rejects(ValueError, finite, float("nan"), "value")
    rejects(TypeError, finite, True, "value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 19.4 independent analytical reference checks")


if __name__ == "__main__":
    run()
