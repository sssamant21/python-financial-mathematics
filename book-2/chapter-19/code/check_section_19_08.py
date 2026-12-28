"""Independent analytic reference checks for Book 02 Section 19.8."""

import math
from collections.abc import Callable
from typing import Any

if not __debug__:
    raise RuntimeError("run with assertions enabled")
from decimal import Decimal, localcontext
from section_19_08 import (
    assessment,
    finite,
    nominal_to_continuous,
    continuous_to_nominal,
    continuous_growth,
    discrete_growth,
    continuous_contributions,
    end_period_contributions,
    euler_account,
    rk4_account,
    depletion_time,
)


def near(a: float, b: float, rel: float = 1e-10, abs_: float = 1e-8) -> None:
    assert math.isclose(a, b, rel_tol=rel, abs_tol=abs_), (a, b)


def rejects(exc: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def payment_checks() -> None:
    with localcontext() as ctx:
        ctx.prec = 120
        for nominal in (-0.5, -0.03, -1e-18, 0.0, 1e-18, 0.06, 0.5):
            for m in (1, 2, 4, 12, 52):
                factor = 1 + Decimal(nominal) / m
                reference = (factor**m).ln()
                rate = nominal_to_continuous(nominal, m)
                assert rate == float(reference)
                assert abs(continuous_to_nominal(rate, m) - nominal) <= 2 * math.ulp(
                    nominal
                )
                for years in (1, 2):
                    for flow in (-120.0, 1200.0):
                        # Independently compound each payment in chronological order.
                        balance = Decimal(1000)
                        for _ in range(m * years):
                            balance = balance * factor + Decimal(flow) / m
                        actual = end_period_contributions(
                            1000, rate, flow, years, m * years
                        )
                        assert abs(actual - float(balance)) <= 4 * math.ulp(actual)
                        stream = continuous_contributions(1000, rate, flow, years)
                        if abs(rate) > 1e-12:
                            assert (stream - actual) * rate * flow > 0
                        if rate == 0:
                            assert actual == stream
    rejects(ValueError, discrete_growth, 1000, 0.06, 12, 1.5)


def run() -> None:
    payment_checks()
    a = assessment()
    r = 12 * math.log(1 + 0.06 / 12)
    near(a["equivalent_continuous_rate"], r)
    near(continuous_to_nominal(r, 12), 0.06)
    near(a["nominal_annual_balance"], 1000 * (1 + 0.06 / 12) ** 12)
    near(a["continuous_annual_balance"], a["nominal_annual_balance"])
    near(continuous_growth(1000, 0, 1), 1000)
    near(discrete_growth(1000, 0, 12, 12), 1000)
    exact = 1000 * math.exp(0.2) + 200 * math.expm1(0.2) / 0.04
    near(a["continuous_flow_balance"], exact)
    near(continuous_contributions(1000, 0, 200, 5), 2000)
    near(end_period_contributions(1000, 0, 200, 5, 60), 2000)
    near(end_period_contributions(0, 5e-324, 100, 0.5, 2), 50)
    # Independent finite geometric sum in high-precision decimal arithmetic.
    with localcontext() as ctx:
        ctx.prec = 60
        for rate in ("0.04", "-0.03", "1e-20"):
            rd = Decimal(rate)
            t = Decimal("2")
            n = 4
            h = t / n
            expected = Decimal("100") * (rd * t).exp() + Decimal("30") * h * sum(
                (rd * h * k).exp() for k in range(n)
            )
            near(
                end_period_contributions(100, float(rd), 30, 2, n),
                float(expected),
                rel=1e-12,
            )
    assert a["monthly_end_period_balance"] < exact
    near(
        a["monthly_end_period_balance"],
        1000 * math.exp(0.2)
        + (200 * 5 / 60) * sum(math.exp(0.04 * (5 - k * 5 / 60)) for k in range(1, 61)),
    )
    comparison = a["one_year_timing"]
    with localcontext() as ctx:
        ctx.prec = 100
        q = Decimal("1.005")
        gross = q**12
        monthly = 1000 * gross + 100 * sum(q**i for i in range(12))
        stream = 1000 * gross + 1200 * (gross - 1) / gross.ln()
        for key, ref in (
            ("continuous", stream),
            ("month_end", monthly),
            ("gap", stream - monthly),
        ):
            assert abs(comparison[key] - float(ref)) < 1e-12
    for n in (10, 20, 40):
        row = a["convergence"][str(n)]
        for method in ("euler", "rk4"):
            error = row[method] - a["continuous_flow_balance"]
            assert row[method + "_signed_error"] == error < 0
            assert row[method + "_absolute_error"] == abs(error)
            assert (
                row[method + "_relative_error"]
                == abs(error) / a["continuous_flow_balance"]
            )
            if n > 10:
                ratio = row[method + "_error_ratio"]
                assert 1.9 < ratio < 2.1 if method == "euler" else 15 < ratio < 17
    assert abs(a["depletion_residual"]) < 1e-10
    errors_e = [a["convergence"][str(n)]["euler_absolute_error"] for n in (10, 20, 40)]
    errors_r = [a["convergence"][str(n)]["rk4_absolute_error"] for n in (10, 20, 40)]
    assert errors_e[2] < errors_e[1] < errors_e[0]
    assert errors_r[2] < errors_r[1] < errors_r[0]
    assert errors_r[0] < errors_e[0]
    near(a["depletion_time"], -math.log(0.6) / 0.04)
    assert depletion_time(1000, 0.04, 40) is None
    assert depletion_time(1000, 0, 100) == 10
    rejects(ValueError, nominal_to_continuous, -12, 12)
    rejects(ValueError, discrete_growth, 1000, 0.06, 12, -1)
    rejects(ValueError, end_period_contributions, 1000, 0.04, 200, 5, 0)
    rejects(ValueError, euler_account, 1000, 0.04, 200, 5, 0)
    rejects(ValueError, rk4_account, 1000, 0.04, 200, 5, 0)
    rejects(ValueError, finite, float("nan"), "value")
    rejects(TypeError, finite, True, "value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 19.8 independent analytic reference checks")


if __name__ == "__main__":
    run()
