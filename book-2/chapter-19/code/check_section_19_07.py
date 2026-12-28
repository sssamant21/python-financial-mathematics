"""Independent analytic reference checks for Book 02 Section 19.7."""

import math
from collections.abc import Callable
from typing import Any
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("run with assertions enabled")
from section_19_07 import (
    assessment,
    finite,
    account,
    depletion_time,
    linear_crossing,
    simulate_jumps,
)


def near(a: float | None, b: float, rel: float = 1e-10, abs_: float = 1e-8) -> None:
    assert a is not None
    assert math.isclose(a, b, rel_tol=rel, abs_tol=abs_), (a, b)


def rejects(
    exc: type[Exception], fn: Callable[..., object], *args: Any, **kwargs: Any
) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def boundary_checks() -> None:
    tiny = math.ulp(0.0)
    rejects(ValueError, simulate_jumps, tiny, 0, 2, 1, [])
    rejects(ValueError, depletion_time, tiny, 0, 2)
    assert simulate_jumps(tiny, 0, 1, 1, [])["event_time"] == tiny
    assert simulate_jumps(0, 0, 1, 1, [])["event_time"] == 0
    for exponent in range(-15, 16):
        time = 2.0**exponent
        for deposit in (
            math.nextafter(time, 0.0),
            time,
            math.nextafter(time, math.inf),
        ):
            row = simulate_jumps(time, 0, 1, deposit, [(deposit, 1)])
            if deposit > time:
                assert row["event_time"] == time and row["status"] == "depleted"
            else:
                assert row["status"] == "completed" and row["event_time"] is None
                assert row["final_balance"] == float(Q(time) - Q(deposit) + 1)
    with localcontext() as ctx:
        ctx.prec = 120
        for a in (1.0, 32.0, 1000.0):
            for r in (-0.125, -0.02, 0.0, 0.04, 0.125):
                for w in (1.0, 4.0, 40.0, 100.0, 200.0):
                    x, k, u = map(D, (a, r, w))
                    result = depletion_time(a, r, w)
                    if u <= k * x:
                        assert result is None
                    else:
                        ref = (u / (u - k * x)).ln() / k if k else x / u
                        assert result == float(ref)


def run() -> None:
    boundary_checks()
    near(account(100, 5e-324, 100, 0.5), 50)
    near(depletion_time(0.5, 5e-324, 1), 0.5)
    simultaneous = simulate_jumps(100, 0, 50, 2, [(2, 1000)])
    assert (
        simultaneous["status"] == "completed" and simultaneous["final_balance"] == 1000
    )
    a = assessment()
    t = -math.log(0.6) / 0.04
    near(a["depletion_positive_rate"], t)
    near(account(1000, 0.04, 100, t), 0)
    near(a["depletion_zero_rate"], 10)
    near(a["depletion_negative_rate"], -math.log1p(0.4) / (-0.02))
    assert a["no_depletion"] is None
    assert depletion_time(1000, 0.04, 39) is None
    assert depletion_time(1000, 0.04, 40) is None
    near(a["threshold_times"]["41"], 25 * math.log(41))
    assert a["threshold_times"]["39"] is None and a["threshold_times"]["40"] is None
    policies = a["policy_examples"]
    assert policies["stop"]["event_time"] == 2
    assert policies["signed"]["final_balance"] == -50
    assert policies["deposit_at_zero"]["final_balance"] == 50
    assert 12 < a["linear_estimate"] < t < 13
    near(
        a["linear_estimate"],
        12 + (5 / 3 - math.exp(0.48)) / (math.exp(0.52) - math.exp(0.48)),
    )
    assert depletion_time(1000, 0, 0) is None
    near(depletion_time(0, 0.04, 100), 0)
    near(linear_crossing(2, 4, 10, -10), 3)
    near(linear_crossing(2, 4, 10, 0), 4)
    jump = 1000 * math.exp(0.05 * 5) + 200 * math.exp(0.05 * 3)
    assert a["jump_balance"]["status"] == "completed"
    near(a["jump_balance"]["final_balance"], jump)
    terminal = a["terminal_depletion"]
    assert terminal["status"] == "depleted"
    near(terminal["event_time"], t)
    near(terminal["final_balance"], 0)
    # Scheduled deposit at t=0 is applied before depletion evaluation.
    near(simulate_jumps(0, 0, 0, 2, [(0, 100)])["final_balance"], 100)
    assert simulate_jumps(1000, 0, 100, 20, [])["status"] == "depleted"
    assert simulate_jumps(1000, 0, 100, 5, [])["status"] == "completed"
    rejects(ValueError, linear_crossing, 2, 1, 10, -10)
    rejects(ValueError, linear_crossing, 2, 4, -10, 10)
    rejects(ValueError, simulate_jumps, 1000, 0.04, 100, 5, [(2, 10), (1, 20)])
    rejects(ValueError, simulate_jumps, 1000, 0.04, 100, 5, [(2, 10), (2, 20)])
    rejects(ValueError, simulate_jumps, 1000, 0.04, 100, 5, [(6, 10)])
    rejects(ValueError, depletion_time, -1, 0.04, 100)
    rejects(ValueError, finite, float("nan"), "value")
    rejects(TypeError, finite, True, "value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 19.7 independent analytic reference checks")


if __name__ == "__main__":
    run()
