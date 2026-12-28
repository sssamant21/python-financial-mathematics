"""Independent reference-check source for Book 02 Section 20.2."""

import math
from collections.abc import Callable
from decimal import Decimal, Context, localcontext
from itertools import product
from section_20_02 import (
    assessment,
    present_value,
    nominal_to_continuous,
    annuity_explicit,
    annuity_closed,
    account,
    depletion_time,
    solve_two_by_two,
)


def near(a: float, b: float, rel: float = 1e-12, abs_: float = 1e-10) -> None:
    assert math.isfinite(a) and math.isfinite(b)
    assert abs(a - b) <= abs_ + rel * abs(b), (a, b)


def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def annuity_grid() -> int:
    # Value remaining payments backward, adding a payment before discounting.
    count = 0
    with localcontext(Context(prec=120)):
        for c, i, n in product(
            (-100.0, 1e-120, 100.0, 1e120),
            (-0.5, -1e-16, 0.0, 1e-16, 0.005, 0.25),
            (0, 1, 2, 12, 24, 60),
        ):
            gross = 1 + Decimal(i)
            end = due = Decimal(0)
            for _ in range(n):
                end = (end + Decimal(c)) / gross
                due = Decimal(c) + due / gross
            ref = float(end)
            for fn in (annuity_explicit, annuity_closed):
                actual = fn(c, i, n)
                assert actual == ref, (c, i, n, actual, ref)
                near(actual * (1 + i), float(due), rel=5e-16, abs_=0)
            count += 1
    return count


def integrate(steps: int) -> float:
    # Classical RK4 for the example, with no exponential call.
    h = 5 / steps
    balance = 1000.0
    for _ in range(steps):
        k1 = 0.04 * balance + 200
        k2 = 0.04 * (balance + h * k1 / 2) + 200
        k3 = 0.04 * (balance + h * k2 / 2) + 200
        k4 = 0.04 * (balance + h * k3) + 200
        balance += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return balance


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    count = annuity_grid()
    data = assessment()
    near(data["present_value"], 1000 / math.exp(0.1))
    near(present_value(1000, 0, 5), 1000)
    near(present_value(1000, 0.05, 0), 1000)
    near(nominal_to_continuous(0.06, 12), 12 * math.log(1 + 0.06 / 12))
    near(data["nominal_one_year_growth"], data["continuous_one_year_growth"])
    near(annuity_explicit(100, 0, 24), 2400)
    near(annuity_closed(100, 0, 24), 2400)
    near(annuity_closed(100, 0.005, 24), sum(100 / (1.005) ** k for k in range(1, 25)))
    near(data["annuity_explicit"], data["annuity_closed"])
    near(annuity_closed(100, 0.005, 0), 0)
    near(
        data["continuous_account"],
        1000 * math.exp(0.2) + 200 * (math.exp(0.2) - 1) / 0.04,
    )
    near(account(1000, 0, 200, 5), 2000)
    for j in (-0.5, -1e-18, 0.0, 1e-18, 0.06, 0.25):
        for m in (1, 2, 12, 365):
            rc = nominal_to_continuous(j, m)
            near(rc, m * math.log1p(j / m), rel=1e-15, abs_=0)
            near(j, m * math.expm1(rc / m), rel=1e-15, abs_=0)
    t = data["depletion_time"]
    assert t is not None
    near(t, -math.log(0.6) / 0.04)
    near(account(1000, 0.04, -100, t), 0)
    assert account(1000, 0.04, -100, t - 1e-6) > 0 > account(1000, 0.04, -100, t + 1e-6)
    assert depletion_time(1024, 0.0625, 64) is None
    assert depletion_time(1024, 0.0625, math.nextafter(64, math.inf)) is not None
    assert depletion_time(1024, 0.0625, math.nextafter(64, 0)) is None
    assert depletion_time(0, 0, 0) == 0
    assert depletion_time(1000, -0.05, 0) is None
    negative = depletion_time(1000, -0.05, 100)
    assert negative is not None
    near(negative, math.log(1.5) / 0.05)
    target = data["continuous_account"]
    coarse, fine = (abs(integrate(n) - target) for n in (10, 20))
    assert fine < 2e-7 and 15 < coarse / fine < 17
    assert account(1000, 0.05, 200, 0) == 1000
    assert present_value(0, 0.05, 2) == 0
    rejects(ValueError, depletion_time, -1, 0, 1)
    rejects(ValueError, account, 1, 0, 1, -1)
    rejects(ValueError, nominal_to_continuous, 0.05, True)
    rejects(ValueError, annuity_closed, 100, 0.05, True)
    assert depletion_time(1000, 0.04, 40) is None
    assert depletion_time(1000, 0, 100) == 10
    x, y = data["linear_system_solution"]
    near(x, 1.6)
    near(y, 1.8)
    near(2 * x + y, 5)
    near(x + 3 * y, 7)
    rejects(ValueError, solve_two_by_two, 1, 2, 2, 4, 5, 7)
    rejects(ValueError, annuity_closed, 100, -1, 10)
    rejects(ValueError, annuity_explicit, 100, 0.01, -1)
    rejects(ValueError, nominal_to_continuous, -12, 12)
    rejects(ValueError, present_value, 1000, 0.05, -1)
    rejects(TypeError, present_value, True, 0.05, 2)
    assert data["runtime_certified"] is False
    assert data["independent_review_completed"] is False
    print(
        f"PASS Section 20.2 including {count} annuity scenarios and 24 rate round trips. RK4 absolute errors {coarse:.6g}, {fine:.6g}"
    )


if __name__ == "__main__":
    run()
