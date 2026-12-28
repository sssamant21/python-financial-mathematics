"""Independent analytic reference checks for Book 02 Section 19.3."""

import math
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from collections.abc import Callable
from typing import Any

if not __debug__:
    raise RuntimeError("run with assertions enabled")
from section_19_03 import (
    assessment,
    finite,
    account,
    depletion_time,
    variable_rate_no_flow,
    piecewise_account,
    euler_account,
)


def near(a: float, b: float, rel: float = 1e-11, abs_: float = 1e-9) -> None:
    assert math.isclose(a, b, rel_tol=rel, abs_tol=abs_), (a, b)


def rejects(exc: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def schedules() -> None:
    # Integrate both flows on the original time axis, rounding only at the end.
    with localcontext() as ctx:
        ctx.prec = 120
        for rate in (-0.04, -1e-18, -1e-8, 0.0, 1e-18, 1e-8, 0.04, 0.125):
            r = D(rate)
            for first in (-50.0, 0.0, 100.0):
                for second in (-25.0, 0.0, 200.0):
                    for switch in (0.25, 2.0, 4.0):
                        total = D(1000)
                        for flow, start, end in (
                            (first, 0.0, switch),
                            (second, switch, 5.0),
                        ):
                            weight = (
                                ((-r * D(start)).exp() - (-r * D(end)).exp()) / r
                                if r
                                else D(end) - D(start)
                            )
                            total += D(flow) * weight
                        expected = float(total * (5 * r).exp())
                        actual = piecewise_account(
                            1000, rate, [(first, switch), (second, 5 - switch)]
                        )
                        assert abs(actual - expected) <= 3 * math.ulp(expected)
        for rate in (0.0, 1e-20, 0.03125, 0.125):
            for initial in (1.0, 64.0, 1024.0):
                for withdrawal in (1.0, 10.0, 128.0, 256.0):
                    crossing = depletion_time(initial, rate, withdrawal)
                    q = D(rate) * D(initial) / D(withdrawal)
                    if q >= 1:
                        assert crossing is None
                    else:
                        expected = float(
                            -(1 - q).ln() / D(rate)
                            if rate
                            else D(initial) / D(withdrawal)
                        )
                        assert crossing == expected


def run() -> None:
    schedules()
    a = assessment()
    exact = 1000 * math.exp(0.2) + 200 * math.expm1(0.2) / 0.04
    near(a["constant_flow_balance"], exact)
    near(a["zero_rate_balance"], 2000)
    near(account(1000, 0.04, 200, 0), 1000)
    near(account(1000, 0, 0, 5), 1000)
    near(a["small_rate_balance"], 1000 * math.exp(5e-8) + 200 * math.expm1(5e-8) / 1e-8)
    t = a["depletion_time"]
    near(t, math.log(100 / (100 - 0.04 * 1000)) / 0.04)
    near(account(1000, 0.04, -100, t), 0, abs_=1e-8)
    assert depletion_time(1000, 0.04, 40) is None
    assert depletion_time(1000, 0.04, 30) is None
    assert depletion_time(1000, 0, 100) == 10
    near(a["time_varying_rate_balance"], 1000 * math.exp(0.03 * 5 + 0.001 * 25))
    near(a["depletion_residual"], 0, abs_=1e-10)
    near(a["piecewise_at_switch"], 3500 * math.exp(0.08) - 2500)
    piece = 3500 * math.exp(0.2) + 2500 * math.exp(0.12) - 5000
    with localcontext() as ctx:
        ctx.prec = 100
        for rate, key in [
            (1e-8, "small_rate_balance"),
            (-1e-8, "negative_small_rate_balance"),
        ]:
            r = D(rate)
            expected = 1000 + (1000 * r + 200) * ((5 * r).exp() - 1) / r
            assert a[key] == float(expected)
    for n in (10, 20, 40):
        h = Q(5, n)
        factor = 1 + Q(0.04) * h
        ref = 1000 * factor**n + 200 * h * sum(factor**i for i in range(n))
        value = a[f"euler_{n}"]
        assert abs(value - float(ref)) <= n * math.ulp(value)
        assert a[f"euler_absolute_error_{n}"] == abs(value - a["constant_flow_balance"])
    near(a["piecewise_balance"], piece)
    errors = [abs(a[f"euler_{n}"] - exact) for n in (10, 20, 40)]
    assert errors[2] < errors[1] < errors[0]
    # Independent differential identity at a sample time.
    t = 2
    balance = account(1000, 0.04, 200, t)
    derivative = 0.04 * 1000 * math.exp(0.04 * t) + 200 * math.exp(0.04 * t)
    near(derivative, 0.04 * balance + 200)
    rejects(ValueError, account, 1000, 0.04, 200, -1)
    rejects(ValueError, depletion_time, 0, 0.04, 100)
    rejects(ValueError, depletion_time, 1000, -0.04, 100)
    rejects(ValueError, euler_account, 1000, 0.04, 200, 5, 0)
    rejects(ValueError, piecewise_account, 1000, 0.04, [(100, -1)])
    rejects(ValueError, finite, float("nan"), "value")
    rejects(TypeError, finite, True, "value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 19.3 independent analytic reference checks")


if __name__ == "__main__":
    run()
