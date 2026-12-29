"""Independent analytic reference checks for Book 02 Section 19.2."""

import math
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from collections.abc import Callable
from typing import Any

if not __debug__:
    raise RuntimeError("run with assertions enabled")
from section_19_02 import (
    assessment,
    finite,
    growth,
    variable_growth,
    logistic,
    quadratic_growth,
    proportional_withdrawals,
)


def near(a: float, b: float, rel: float = 1e-11, abs_: float = 1e-10) -> None:
    assert math.isclose(a, b, rel_tol=rel, abs_tol=abs_), (a, b)


def rejects(exc: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def references() -> None:
    with localcontext() as ctx:
        ctx.prec = 120
        for start in (1.0, 200.0, 1000.0, 2000.0):
            for rate in (0.001, 0.04, 0.4):
                for t in (0.0, 0.125, 1.0, 5.0, 25.0):
                    a, r, time = map(D, (start, rate, t))
                    multiplier = (r * time).exp()
                    expected = 1 / (1 / D(1000) + (1 / a - 1 / D(1000)) / multiplier)
                    assert logistic(start, rate, 1000, t) == float(expected)
                    for w in (0.0, 0.04, 0.06):
                        reference = a * multiplier / (D(w) * time).exp()
                        assert proportional_withdrawals(start, rate, w, t) == float(
                            reference
                        )
        for start in (1.0, 100.0, 1024.0):
            for k in (0.001, 0.125, 1.0):
                pole = 1 / (Q(start) * Q(k))
                center = float(pole)
                for time_f in (
                    math.nextafter(center, 0.0),
                    center,
                    math.nextafter(center, math.inf),
                ):
                    if Q(time_f) >= pole:
                        rejects(ValueError, quadratic_growth, start, k, time_f)
                    else:
                        expected_q = 1 / (1 / Q(start) - Q(k) * Q(time_f))
                        assert quadratic_growth(start, k, time_f) == float(expected_q)


def run() -> None:
    references()
    a = assessment()
    assert a["fixed_withdrawal_per_year"] == 60
    assert a["fixed_equilibrium"] == 1500
    near(a["fixed_balance_year_5"], 1500 - 500 * math.exp(0.2))
    near(a["fixed_depletion_years"], 25 * math.log(3))
    near(1500 - 500 * math.exp(0.04 * a["fixed_depletion_years"]), 0)
    assert a["fixed_balance_year_5"] < a["proportional_withdrawals"]
    assert a["logistic_capacity_equilibrium"] == 1000
    near(a["logistic_above_capacity"], 1000 / (1 - 0.5 * math.exp(-2)))
    near(a["exponential_growth"], 1000 * math.exp(0.12))
    near(growth(0, 0.04, 3), 0)
    near(growth(1000, -0.04, 3), 1000 * math.exp(-0.12))
    near(a["variable_growth"], 1000 * math.exp(0.03 * 5 + 0.001 * 25))
    near(variable_growth(1000, 0.03, 0.002, 0), 1000)
    expected_logistic = 1000 / (1 + 4 * math.exp(-2))
    near(a["logistic"], expected_logistic)
    near(logistic(200, 0.4, 1000, 0), 200)
    near(logistic(1000, 0.4, 1000, 5), 1000)
    near(a["logistic_zero_equilibrium"], 0)
    near(a["quadratic_growth_before_singularity"], 200)
    near(a["quadratic_singularity_time"], 10)
    near(a["proportional_withdrawals"], 1000 * math.exp(-0.1))
    # Analytical ODE identity: logistic derivative = r*A*(1-A/K).
    t = 2
    q = 4 * math.exp(-0.4 * t)
    exact_derivative = 1000 * 0.4 * q / (1 + q) ** 2
    balance = logistic(200, 0.4, 1000, t)
    near(exact_derivative, 0.4 * balance * (1 - balance / 1000))
    rejects(ValueError, logistic, -1, 0.4, 1000, 5)
    rejects(ValueError, logistic, 200, 0.4, 0, 5)
    rejects(ValueError, quadratic_growth, 100, 0.001, 10)
    rejects(ValueError, quadratic_growth, 100, 0.001, 11)
    rejects(ValueError, proportional_withdrawals, 1000, 0.04, -0.06, 5)
    rejects(ValueError, growth, 1000, 0.04, -1)
    rejects(ValueError, finite, float("nan"), "value")
    rejects(TypeError, finite, True, "value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 19.2 independent analytic reference checks")


if __name__ == "__main__":
    run()
