"""Reference checks for Section 4.5."""
import math
from decimal import Decimal, localcontext
from typing import Callable, ParamSpec
from section_4_04 import effective_annual_rate
from section_4_05 import (real, log_ratio, periods_to_target,
    periodic_rate_from_values, nominal_rate_from_values,
    continuous_time_to_target, continuous_rate_from_values,
    first_period_at_least)

P = ParamSpec("P")


def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-11, abs_tol=0), (a, b)

def rejects(error: type[Exception], fn: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    assert 1000 * Decimal("1.05")**14 < 2000 < 1000 * Decimal("1.05")**15
    assert 100 * Decimal("1.1") < 115 < 100 * Decimal("1.1")**2
    for pct in range(1, 101):
        boundary = (100 + pct)**2
        for delta, expected in ((-1, 2), (0, 2), (1, 3)):
            assert first_period_at_least(10000, boundary + delta, pct / 100) == expected
    assert first_period_at_least(10000, math.nextafter(10609., math.inf), .03) == 3
    assert first_period_at_least(1, 2, 1e-12) == 693147180561
    rejects(ValueError, first_period_at_least, 1, 2, 1e-13)
    observed = Decimal("1126.82503013") / 1000
    implied = 12 * (observed ** (Decimal(1) / 12) - 1)
    close(nominal_rate_from_values(1000, 1126.82503013, 12, 12), float(implied))
    assert round(float(implied), 8) == .12
    close(effective_annual_rate(.12, 12), .12682503013196972)
    with localcontext() as ctx:
        ctx.prec = 100
        for end in (1 - 1e-12, 1 + 1e-12, math.nextafter(1., 0.), math.nextafter(1., 2.)):
            change = Decimal.from_float(end).ln()
            close(continuous_rate_from_values(1, end, 5), float(change / 5))
            close(periodic_rate_from_values(1, end, 5), float((change / 5).exp() - 1))
            step = math.copysign(1e-14, end - 1)
            close(periods_to_target(1, end, step),
                  float(change / (1 + Decimal.from_float(step)).ln()))
            close(continuous_time_to_target(1, end, step),
                  float(change / Decimal.from_float(step)))
    close(log_ratio(1, 1e-16), math.log(1e-16))
    close(periods_to_target(1, 1, -.2), 0)
    rejects(OverflowError, periodic_rate_from_values, 1, 1e-20, 1)
    rejects(OverflowError, nominal_rate_from_values, 1, 1e308, 1, 12)
    rejects(TypeError, nominal_rate_from_values, 100, 110, 1.5, 12)
    rejects(ValueError, periods_to_target, 100, 101, 0)
    rejects(ValueError, continuous_time_to_target, 100, 100, 0)
    rejects(ValueError, periods_to_target, 100, 150, -.1)
    close(periods_to_target(1000, 2000, 0.05), math.log(2)/math.log1p(0.05))
    assert first_period_at_least(1000, 2000, 0.05) == 15
    assert first_period_at_least(100, 100, 0.1) == 0
    assert first_period_at_least(100, 110, 0.1) == 1
    assert first_period_at_least(100, 115, 0.1) == 2
    close(periodic_rate_from_values(200, 242, 2), 0.1)
    close(nominal_rate_from_values(1000, 1000*1.01**12, 12, 12), 0.12)
    close(continuous_rate_from_values(100, 150, 5), math.log(1.5)/5)
    close(continuous_time_to_target(100, 150, math.log(1.5)/5), 5)
    close(continuous_time_to_target(200, 100, -math.log(2)), 1)
    close(periods_to_target(200, 100, -0.5), 1)
    close(log_ratio(100, 100), 0)
    for rate in (-0.4, -0.1, 0.01, 0.1):
        for n in (1, 2, 5, 10):
            final = 100 * (1 + rate)**n
            close(periodic_rate_from_values(100, final, n), rate)
            close(periods_to_target(100, final, rate), n)
    rejects(ValueError, periods_to_target, 100, 80, 0.05)
    rejects(ValueError, periods_to_target, 100, 100, 0)
    rejects(ValueError, periods_to_target, 100, 100, -1)
    rejects(ValueError, periodic_rate_from_values, 100, 100, 0)
    rejects(ValueError, continuous_time_to_target, 100, 150, 0)
    rejects(ValueError, continuous_time_to_target, 100, 50, 0.1)
    rejects(ValueError, continuous_rate_from_values, 100, 0, 1)
    rejects(ValueError, first_period_at_least, 100, 200, -0.1)
    rejects(ValueError, first_period_at_least, 100, 90, 0.1)
    rejects(TypeError, nominal_rate_from_values, 100, 110, 1, True)
    rejects(TypeError, real, True, "x")
    rejects(ValueError, real, float("nan"), "x")
    print("PASS: Section 4.5 reference checks")

if __name__ == "__main__":
    run()
