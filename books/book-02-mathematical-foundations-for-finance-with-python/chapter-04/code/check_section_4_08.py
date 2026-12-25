"""Reference checks for Section 4.8."""
import math
from decimal import Decimal, localcontext
from typing import Callable, ParamSpec
from section_4_08 import (
    finite, continuous_future_value, relative_fv_sensitivity_to_rate,
    periodic_relative_fv_sensitivity, implied_continuous_rate,
    implied_rate_sensitivity_to_final, implied_time,
    time_sensitivity_to_rate, central_difference)

P = ParamSpec("P")


def close(a: float, b: float, rel: float = 1e-7, absolute: float = 0) -> None:
    assert math.isclose(a, b, rel_tol=rel, abs_tol=absolute), (a, b)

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
    with localcontext() as ctx:
        ctx.prec = 100
        for shock in (-.001, .001):
            exact = float((Decimal(str(shock)) * 30).exp() - 1)
            base_value = continuous_future_value(1000, .05, 30)
            actual = continuous_future_value(1000, .05 + shock, 30) / base_value - 1
            close(actual, exact, rel=1e-12)
            assert .00044 < exact - 30 * shock < .00046
        close(continuous_future_value(1e300, -800, 1),
              float(Decimal("1e300") * Decimal(-800).exp()), rel=1e-12)
        close(implied_continuous_rate(1, 1e-16, 1), float(Decimal("1e-16").ln()), rel=1e-14)
        close(implied_rate_sensitivity_to_final(1e200, 1e110), 1e-310, rel=1e-12)
        for ratio in ("0.999999", "1.001", "1.002001"):
            close(implied_continuous_rate(1, float(ratio), 1),
                  float(Decimal(ratio).ln()), rel=1e-9)
    close(central_difference(lambda p: implied_continuous_rate(p, 150, 5),
                             100, .001), -1/500)
    close(central_difference(lambda t: implied_continuous_rate(100, 150, t),
                             5, .0001), -math.log(1.5)/25)
    close(central_difference(lambda r: implied_time(100, 150, r), .08, 1e-6),
          time_sensitivity_to_rate(100, 150, .08))
    for i in (-.9, 0., .05):
        for n in (1, 10, 120):
            estimate = central_difference(lambda x: math.log((1+x)**n), i, 1e-6)
            close(estimate, periodic_relative_fv_sensitivity(i, n))
    close(periodic_relative_fv_sensitivity(-.99, 0), 0)
    close(implied_continuous_rate(100, 100, 1), 0)
    close(implied_continuous_rate(100, 100.01, 1), .0000999950003333)
    close(time_sensitivity_to_rate(100, 100, .01), 0)
    close(implied_time(200, 100, -math.log(2)), 1)
    close(continuous_future_value(continuous_future_value(100, .02, 1), .08, 1),
          continuous_future_value(100, .05, 2))
    close(central_difference(lambda x: x/2, 0, 1e308), .5)
    rejects(ValueError, implied_time, 100, 100, 0)
    rejects(ValueError, implied_time, 100, 150, -.1)
    rejects(ValueError, central_difference, lambda x: math.inf, 1, .1)
    rejects(OverflowError, central_difference, lambda x: x, 1e308, 1e308)
    rejects(OverflowError, implied_rate_sensitivity_to_final, 1e300, 1e300)
    rejects(ValueError, periodic_relative_fv_sensitivity, .1, True)
    steps = (10., 1., .1, .01, .001, 1e-5, 1e-7, 1e-9, 1e-11, 1e-13)
    errors = [abs(central_difference(lambda f: implied_continuous_rate(100, f, 5),
                                     150., h) - 1/750) for h in steps]
    assert errors[4] < 1e-12 and errors[4] < min(errors[0], errors[-1])
    close(continuous_future_value(1000, 0.05, 30), 1000*math.exp(1.5))
    close(relative_fv_sensitivity_to_rate(30), 30)
    close(periodic_relative_fv_sensitivity(0.05, 10), 10/1.05)
    close(implied_continuous_rate(100, 150, 5), math.log(1.5)/5)
    close(implied_rate_sensitivity_to_final(150, 5), 1/750)
    close(implied_time(100, 150, math.log(1.5)/5), 5)
    close(time_sensitivity_to_rate(100, 150, 0.08),
          -math.log(1.5)/0.08**2)
    r, t = 0.05, 30
    # Derivative of log future value with respect to the rate equals time.
    numerical = central_difference(
        lambda rate: math.log(continuous_future_value(1000, rate, t)),
        r, 1e-5)
    close(numerical, t)
    # Derivative of implied rate with respect to final value.
    numerical = central_difference(
        lambda final: implied_continuous_rate(100, final, 5),
        150, 1e-3)
    close(numerical, implied_rate_sensitivity_to_final(150, 5))
    # A 10-basis-point rate change across 30 years has about 3% effect.
    base = continuous_future_value(1000, 0.05, 30)
    changed = continuous_future_value(1000, 0.051, 30)
    close(changed/base - 1, math.expm1(0.03))
    rejects(ValueError, implied_time, 100, 150, 0)
    rejects(ValueError, implied_time, 100, 50, 0.05)
    rejects(ValueError, implied_continuous_rate, 100, 150, 0)
    rejects(ValueError, periodic_relative_fv_sensitivity, -1, 5)
    rejects(ValueError, periodic_relative_fv_sensitivity, 0.1, -1)
    rejects(ValueError, central_difference, lambda x: x*x, 1.0, 0)
    rejects(ValueError, central_difference, lambda x: x*x, 1.0, 1e-20)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("inf"), "x")
    print("PASS: Section 4.8 reference checks")

if __name__ == "__main__":
    run()
