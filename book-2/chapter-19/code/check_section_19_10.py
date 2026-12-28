"""Independent analytical reference checks for Book 02 Section 19.10."""

import math
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from collections.abc import Callable
from typing import Any

if not __debug__:
    raise RuntimeError("run with assertions enabled")
from section_19_10 import (
    assessment,
    finite,
    exact_account,
    classify_equilibrium,
    euler,
    rk4,
    depletion_time,
    deposit_at,
)


def near(a: float, b: float, rel: float = 1e-10, abs_: float = 1e-8) -> None:
    assert math.isclose(a, b, rel_tol=rel, abs_tol=abs_), (a, b)


def rejects(exc: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def timing_checks() -> None:
    with localcontext() as ctx:
        ctx.prec = 150
        for rate in (-600.0, -10.0, -0.05, 0.0, 0.05, 10.0, 600.0):
            for time in (
                0.0,
                2.0**-55,
                2.0**-54,
                0.1,
                0.3,
                0.5,
                math.nextafter(1.0, 0.0),
                1.0,
            ):
                for amount in (-1.0, 1.0):
                    expected = float(D(amount) * (D(rate) * (1 - D(time))).exp())
                    assert deposit_at(0, rate, amount, time, 1) == expected
    assert deposit_at(1, 0, -2, 0, 1) == -1
    rejects(ValueError, deposit_at, 1e308, 0, 1e308, 0, 1)


def run() -> None:
    timing_checks()
    a = assessment()
    exact = 1000 * math.exp(0.1)
    near(a["exact_growth"], exact)
    near(a["contributions"], 1000 * math.exp(0.2) + 200 * math.expm1(0.2) / 0.04)
    near(exact_account(1000, 0, 200, 5), 2000)
    assert classify_equilibrium(-1) == "asymptotically_stable"
    assert classify_equilibrium(1) == "unstable"
    assert classify_equilibrium(0) == "inconclusive"
    near(a["withdrawal_equilibrium"], 100 / 0.04)
    near(a["mean_reversion_half_life"], math.log(2) / 0.5)
    near(a["depletion_time"], -math.log(0.6) / 0.04)
    assert depletion_time(1000, 0.04, 40) is None
    assert depletion_time(1000, 0, 100) == 10
    report = a["terminal_simulation"]
    assert report["status"] == "depleted" and report["final_balance"] == 0
    assert report["depletion_time"] == report["final_time"] == a["depletion_time"]
    assert report["events"] == [{"time": a["depletion_time"], "type": "depletion"}]
    with localcontext() as ctx:
        ctx.prec = 100
        ref = (D(5) / 3).ln() * 25
        assert abs(float(ref) - report["final_time"]) <= math.ulp(float(ref))
        assert abs(2500 - 1500 * (D(".04") * D(report["final_time"])).exp()) < D(
            "1e-10"
        )
        near(math.exp(a["equivalent_continuous_rate"]), float(D("1.005") ** 12))
    assert a["withdrawal_equilibrium_classification"] == "unstable"
    near(a["deposit_at_year_two"], 1000 * math.exp(0.25) + 200 * math.exp(0.15))
    e_errors = []
    r_errors = []
    for n in (10, 20, 40):
        row = a["convergence"][str(n)]
        near(row["euler"], 1000 * (1 + 0.1 / n) ** n)
        z = Q(0.05) * 2 / n
        expected = float(1000 * (1 + z + z * z / 2 + z**3 / 6 + z**4 / 24) ** n)
        assert abs(row["rk4"] - expected) <= n * math.ulp(expected)
        for method in ("euler", "rk4"):
            assert row[method + "_absolute_error"] == abs(
                row[method] - a["exact_growth"]
            )
        if n > 10:
            assert 1.98 < row["euler_ratio"] < 2.01
            assert 15 < row["rk4_ratio"] < 17
        e_errors.append(row["euler_absolute_error"])
        r_errors.append(row["rk4_absolute_error"])
    assert e_errors[2] < e_errors[1] < e_errors[0]
    assert r_errors[2] < r_errors[1] < r_errors[0]
    assert r_errors[0] < e_errors[0]
    assert 1.8 < e_errors[0] / e_errors[1] < 2.2
    assert 12 < r_errors[0] / r_errors[1] < 20
    rejects(ValueError, euler, 1000, 0.05, 0, 2, 0)
    rejects(ValueError, rk4, 1000, 0.05, 0, 2, 0)
    rejects(ValueError, exact_account, 1000, 0.05, 0, -1)
    rejects(ValueError, deposit_at, 1000, 0.05, 200, 6, 5)
    rejects(ValueError, finite, float("nan"), "value")
    rejects(TypeError, finite, True, "value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 19.10 independent analytical reference checks")


if __name__ == "__main__":
    run()
