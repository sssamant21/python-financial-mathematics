"""Reference checks for Section 4.2."""
import math
from decimal import Decimal as D, localcontext
from itertools import product
from typing import Callable, ParamSpec

P = ParamSpec("P")
from section_4_02 import (finite, continuous_value, continuous_present_value,
                          continuous_rate, time_to_target, effective_rate,
                          continuous_rate_from_effective)


def close(actual: float, expected: float) -> None:
    assert math.isclose(actual, expected, rel_tol=1e-12, abs_tol=0.0), (
        actual, expected)


def rejects(error: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)



def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    close(continuous_value(100, 0, 5), 100)
    close(continuous_value(100, math.log(1.1), 2), 121)
    close(continuous_value(500, -math.log(2), 1), 250)
    close(continuous_present_value(1000, 0.05, 3), 1000*math.exp(-0.15))
    close(continuous_present_value(0, 0.05, 3), 0)
    close(continuous_rate(100, 121, 2), math.log(1.21)/2)
    close(time_to_target(100, 200, 0.06), math.log(2)/0.06)
    close(time_to_target(200, 100, -0.06), math.log(0.5)/(-0.06))
    close(time_to_target(100, 100, 0.06), 0)
    close(effective_rate(math.log1p(0.05)), 0.05)
    close(continuous_rate_from_effective(0.1), math.log1p(0.1))
    for rate in (-0.5, -0.01, 0, 1e-12, 0.1, 0.5):
        close(continuous_rate_from_effective(effective_rate(rate)), rate)
    for rate in (-0.2, 0.03, 0.15):
        for time in (0, 1, 2, 10):
            result = continuous_value(100, rate, time)
            close(continuous_present_value(result, rate, time), 100)
    rejects(ValueError, continuous_rate, 0, 100, 2)
    rejects(ValueError, continuous_rate, 100, 100, 0)
    rejects(ValueError, time_to_target, 100, 200, 0)
    rejects(ValueError, time_to_target, 100, 50, 0.1)
    rejects(ValueError, continuous_value, 100, 0.1, -1)
    rejects(ValueError, continuous_present_value, -1, 0.1, 1)
    rejects(ValueError, continuous_rate_from_effective, -1)
    rejects(ValueError, finite, float("nan"), "value")
    rejects(ValueError, finite, float("inf"), "value")
    rejects(TypeError, finite, True, "value")
    # E3–E7 and the section's printed precision.
    close(continuous_rate(100, 200, 10), 0.06931471805599453)
    close(continuous_present_value(500, 0.03, 4), 443.46021835857874)
    close(effective_rate(math.log(1.05)), 0.05)
    for invalid in (0, -2):
        rejects(ValueError, math.log, invalid)
        rejects(ValueError, continuous_rate, 100, invalid, 1)
        rejects(ValueError, time_to_target, 100, invalid, 0.05)
    rejects(ValueError, time_to_target, 100, 100, 0)
    rejects(ValueError, time_to_target, 100, 200, -0.1)
    assert continuous_value(0, 1000, 1) == continuous_present_value(0, -1000, 1) == 0
    for r in (1e-20, -1e-20, 1e-12, -1e-12):
        close(continuous_rate_from_effective(effective_rate(r)), r)
    for exponent in (-2000, -800, 800, 2000):
        rejects(OverflowError, continuous_value, 1, exponent, 1)
        rejects(OverflowError, continuous_present_value, 1, -exponent, 1)
    rejects(OverflowError, continuous_value, 1e308, 1, 1)
    rejects(OverflowError, effective_rate, -40)
    rejects(OverflowError, effective_rate, 1000)
    rejects(OverflowError, continuous_rate, 1, 2, 5e-324)
    rejects(OverflowError, time_to_target, 1, 2, 5e-324)
    rejects(ValueError, finite, 10**400, "value")
    # Independent reference on the exact binary inputs, including adjacent floats.
    with localcontext() as ctx:
        ctx.prec = 80
        amounts = (1e-300, 0.1, 1.0, math.nextafter(1.0, 2.0), 100.0, 1e300)
        for a, b in product(amounts, repeat=2):
            log_ratio = (D(b) / D(a)).ln()
            close(continuous_rate(a, b, 3), float(log_ratio / 3))
            rate = 0.25 if b >= a else -0.25
            close(time_to_target(a, b, rate), float(log_ratio / D(rate)))
        for a, exponent in product(amounts, (-800, -700, -1, 0, 1, 700, 800)):
            expected = float(D(a) * D(exponent).exp())
            if expected == 0 or not math.isfinite(expected):
                rejects(OverflowError, continuous_value, a, exponent, 1)
                rejects(OverflowError, continuous_present_value, a, -exponent, 1)
            else:
                close(continuous_value(a, exponent, 1), expected)
                close(continuous_present_value(a, -exponent, 1), expected)
    print("PASS: Section 4.2 reference checks")

if __name__ == "__main__":
    run()
