"""Reference checks for Section 4.7."""
import math
from decimal import Decimal, localcontext
from fractions import Fraction
from typing import Callable, ParamSpec

from section_4_02 import time_to_target
from section_4_07 import (
    finite, log_change, simple_change, cumulative_log_change,
    cumulative_simple_change, log_periodic_factor, periodic_factor,
    effective_annual_rate, continuous_ear, continuous_from_ear)

P = ParamSpec("P")


def close(a: float, b: float, rel: float = 1e-12, absolute: float = 0) -> None:
    assert math.isclose(a, b, rel_tol=rel, abs_tol=absolute), (a, b)

def rejects(error: type[Exception], fn: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError(f"expected {error.__name__}")

def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    with localcontext() as ctx:
        ctx.prec = 100
        for x in (-1e-30, -1e-16, -1e-8, 1e-30, 1e-16, 1e-8):
            d = Decimal.from_float(x)
            close(log_change(x), float((1 + d).ln()))
            close(simple_change(x), float(d.exp() - 1))
            close(cumulative_simple_change((x, -x)), float(-d*d))
        for rate in (-.25, -1e-16, 0., 1e-16, .12):
            for m in (1, 2, 4, 12, 365):
                factor = (1 + Decimal.from_float(rate) / m)**m
                close(effective_annual_rate(rate, m), float(factor - 1))
                close(log_periodic_factor(rate, m, m), float(factor.ln()))
        close(cumulative_simple_change((1e-12,)*1000),
              float((1 + Decimal.from_float(1e-12))**1000 - 1))
        close(simple_change(.03 * 2), float(Decimal(".06").exp() - 1))
        near = math.nextafter(-3., 0.)
        close(log_periodic_factor(near, 3, 1), float(((3 + Decimal(near))/3).ln()))
        assert Decimal("0.1") * 3 == Decimal("0.3")
        assert Decimal.from_float(.1) != Decimal("0.1")
        assert Fraction(1, 10) * 3 == Fraction(3, 10)
    # Opposite returns compound to -x**2, even if the float product vanishes.
    for tiny in (1e-162, 1e-210, math.ulp(0.0)):
        for pair in ((tiny, -tiny), (-tiny, tiny)):
            rejects(OverflowError, cumulative_log_change, pair)
            rejects(OverflowError, cumulative_simple_change, pair)
    close(cumulative_simple_change((1e-160, -1e-160)), -1e-320)
    close(cumulative_simple_change((3.0, -0.5, -0.5)), 0)
    assert math.ulp(1.) == 2**-52
    rounded = 1. + 1e-16
    assert log_change(rounded - 1.) == 0
    assert math.isinf(math.prod([2.] * 1100))
    close(cumulative_log_change([1.] * 1100), 1100 * math.log(2))
    close(cumulative_simple_change([1.] * 1100 + [-.5] * 1100), 0)
    for r, expected in ((.01, .0001), (1e-6, 1.)):
        shift = time_to_target(1, math.exp(1e-6), r) - time_to_target(1, 1, r)
        close(shift, expected, rel=1e-9)
    rejects(OverflowError, simple_change, -40)
    rejects(OverflowError, continuous_ear, -40)
    rejects(OverflowError, effective_annual_rate, -50, 100)
    rejects(OverflowError, periodic_factor, -.5, 1, 1100)
    rejects(OverflowError, cumulative_simple_change, [-.5]*60)
    rejects(TypeError, log_periodic_factor, .1, True, 1)
    rejects(TypeError, log_periodic_factor, .1, 1, False)
    assert math.log(1 + 1e-16) == 0.0
    assert log_change(1e-16) > 0
    close(log_change(1e-16), 1e-16, absolute=1e-30)
    close(simple_change(1e-16), 1e-16, absolute=1e-30)
    close(cumulative_log_change((1.0, -0.5)), 0)
    close(cumulative_simple_change((1.0, -0.5)), 0)
    close(cumulative_simple_change((0.1, -0.05, 0.08)), 0.1286)
    close(log_periodic_factor(0.12, 12, 12), 12 * math.log1p(0.01))
    close(periodic_factor(0.12, 12, 12), 1.01**12)
    close(effective_annual_rate(0.12, 12), 1.01**12 - 1)
    close(log_periodic_factor(0, 12, 0), 0)
    close(cumulative_log_change((0.0,)*10000), 0)
    for r in (-0.9, -0.1, 0, 1e-12, 0.05, 0.5):
        close(continuous_ear(continuous_from_ear(r)), r)
        close(simple_change(log_change(r)), r)
    rejects(ValueError, log_change, -1)
    rejects(ValueError, log_change, -1.2)
    rejects(ValueError, log_periodic_factor, -1, 1, 2)
    rejects(ValueError, log_periodic_factor, 0.1, 0, 2)
    rejects(ValueError, log_periodic_factor, 0.1, 12, -1)
    rejects(TypeError, log_periodic_factor, 0.1, 12, 1.5)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    rejects(ValueError, finite, float("inf"), "x")
    rejects(OverflowError, simple_change, 1000)
    print("PASS: Section 4.7 reference checks")

if __name__ == "__main__":
    run()
