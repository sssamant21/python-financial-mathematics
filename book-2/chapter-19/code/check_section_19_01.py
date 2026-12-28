"""Independent analytic reference checks for Book 02 Section 19.1."""

import math
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from collections.abc import Callable
from typing import Any

if not __debug__:
    raise RuntimeError("run with assertions enabled")
from section_19_01 import (
    assessment,
    finite,
    growth,
    account,
    continuous_from_effective,
    effective_from_continuous,
    euler_account,
)


def near(a: float, b: float, rel: float = 1e-11, abs_: float = 1e-10) -> None:
    assert math.isclose(a, b, rel_tol=rel, abs_tol=abs_), (a, b)


def rejects(exc: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def reference_grid() -> None:
    with localcontext() as ctx:
        ctx.prec = 120
        for initial in (0.0, 1000.0, -25.0):
            for rate in (-0.05, -1e-18, 0.0, 1e-18, 0.04, 0.5):
                for flow in (-100.0, 0.0, 200.0):
                    for years in (0.5, 5.0):
                        a, r, u, t = map(D, (initial, rate, flow, years))
                        # Integrate the Taylor series of the growth factor term by term.
                        term = D(1)
                        factor = D(0)
                        for k in range(100):
                            term *= r * t / (k + 1) if k else D(1)
                            factor += term
                        expected = float(a + t * (r * a + u) * factor)
                        assert account(initial, rate, flow, years) == expected
                        if not flow:
                            assert growth(initial, rate, years) == expected


def run() -> None:
    reference_grid()
    near(account(0, 5e-324, 100, 0.5), 50)
    a = assessment()
    near(a["annual_effective_growth_2_years"], 1102.5)
    assert type(a["depletion_years"]) is int
    assert a["depletion_years"] == 10 and a["balance_at_depletion"] == 0
    assert a["unconstrained_year_11"] == -100
    for n in (10, 20, 40):
        reference = 1000 * (1 + Q(0.05) * 2 / n) ** n
        value = a[f"growth_euler_{n}"]
        assert abs(value - float(reference)) <= n * math.ulp(value)
        assert a[f"growth_euler_absolute_error_{n}"] == abs(value - a["growth_2_years"])
    assert account(10, 1e300, 50, 0) == euler_account(10, 1e300, 50, 0, 1) == 10
    assert account(1000, 0.125, -125, 10000) == 1000
    assert euler_account(1e308, -2, 0, 1, 1) == -1e308
    assert effective_from_continuous(1e-20) == continuous_from_effective(1e-20) == 1e-20
    edge = math.nextafter(-1.0, 0.0)
    assert effective_from_continuous(continuous_from_effective(edge)) == edge
    rejects(ValueError, effective_from_continuous, -1000)
    rejects(ValueError, effective_from_continuous, 1000)
    rejects(ValueError, account, 1, math.inf, 0, 1)
    rejects(ValueError, euler_account, 1, 0, math.nan, 1, 1)
    exact = 1000 * math.exp(0.1)
    near(a["growth_2_years"], exact)
    near(growth(1000, 0, 2), 1000)
    near(growth(0, 0.05, 2), 0)
    near(growth(1000, -0.05, 2), 1000 * math.exp(-0.1))
    near(a["zero_rate_account"], 2000)
    near(a["account_with_flow"], 1000 * math.exp(0.2) + 200 * math.expm1(0.2) / 0.04)
    near(account(1000, 0, -100, 10), 0)
    near(continuous_from_effective(0.05), math.log(1.05))
    near(effective_from_continuous(0.05), math.exp(0.05) - 1)
    near(continuous_from_effective(effective_from_continuous(0.05)), 0.05)
    errors = [abs(a[f"growth_euler_{n}"] - exact) for n in (10, 20, 40)]
    assert errors[2] < errors[1] < errors[0]
    near(euler_account(1000, 0, -100, 10, 40), 0, abs_=1e-8)
    rejects(ValueError, growth, 1000, 0.05, -1)
    rejects(ValueError, account, 1000, 0, 100, -1)
    rejects(ValueError, continuous_from_effective, -1)
    rejects(ValueError, euler_account, 1000, 0.05, 0, 2, 0)
    rejects(ValueError, euler_account, 1000, 0.05, 0, 2, True)
    rejects(ValueError, finite, float("nan"), "value")
    rejects(TypeError, finite, True, "value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 19.1 independent analytic reference checks")


if __name__ == "__main__":
    run()
