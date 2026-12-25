"""Reference checks for Section 4.4."""
import math
from decimal import Decimal, localcontext
from typing import Callable, ParamSpec
from section_4_04 import (finite, positive_frequency, periods_count,
    periodic_factor, periodic_future_value, periodic_present_value,
    effective_annual_rate, nominal_from_effective,
    continuous_future_value, continuous_present_value,
    continuous_from_effective, effective_from_continuous,
    continuous_from_nominal)

P = ParamSpec("P")


def close(actual: float, expected: float) -> None:
    assert math.isclose(actual, expected, rel_tol=1e-11, abs_tol=0), (
        actual, expected)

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
    close(periodic_factor(.08, 2, 6), 1.265319018496)
    close(periodic_future_value(1000, .10, 1, 1), 1100)
    close(periodic_future_value(1000, .10, 12, 12), 1104.713067441297)
    close(continuous_from_effective(.05), .048790164169432)
    close(continuous_future_value(1, continuous_from_effective(.10), 2), 1.21)
    close(periodic_factor(.1, 1, 2), 1.21)
    with localcontext() as ctx:
        ctx.prec = 100
        for quote in ("-0.12", "0.12", "1e-12", "-1e-12", "0"):
            j = Decimal(quote)
            for m in (1, 2, 4, 12, 365):
                factor = (1 + j / m) ** m
                close(effective_annual_rate(float(j), m), float(factor - 1))
                close(continuous_from_nominal(float(j), m), float(factor.ln()))
                close(nominal_from_effective(float(j), m),
                      float(m * ((1 + j) ** (Decimal(1) / m) - 1)))
        close(periodic_present_value(1e-300, -.5, 1, 1100),
              float(Decimal("1e-300") * 2**1100))
        close(periodic_future_value(1e-300, 1, 1, 1100),
              float(Decimal("1e-300") * 2**1100))
        close(continuous_future_value(1e300, -800, 1),
              float(Decimal("1e300") * Decimal(-800).exp()))
    for fixed in (-.12, .12):
        factors = [periodic_factor(fixed, k, k) for k in (1, 2, 4, 12, 365, 10000, 1000000)]
        limit = math.exp(fixed)
        assert all(a < b for a, b in zip(factors, factors[1:]))
        assert 0 < limit - factors[-1] < 1e-8
    near = math.nextafter(-3., 0.)
    close(periodic_factor(near, 3, 1), (3 + near) / 3)
    close(continuous_present_value(0, -800, 1), 0)
    rejects(OverflowError, periodic_factor, -.5, 1, 1100)
    rejects(OverflowError, effective_from_continuous, -40)
    rejects(OverflowError, effective_annual_rate, -50, 100)
    rejects(OverflowError, periodic_future_value, 1e308, 1, 1, 2)
    rejects(ValueError, periodic_present_value, -1, .1, 12, 3)
    rejects(ValueError, periodic_factor, -12, 12, 0)
    rejects(ValueError, continuous_from_effective, -1)
    rejects(ValueError, continuous_future_value, 1, math.inf, 1)
    close(periodic_future_value(1000, 0.12, 1, 1), 1120)
    close(periodic_future_value(1000, 0.12, 2, 2), 1123.6)
    close(periodic_future_value(1000, 0.12, 4, 4), 1125.50881)
    close(periodic_future_value(1000, 0.12, 12, 12),
          1000 * (1.01)**12)
    close(continuous_future_value(1000, 0.12, 1), 1000*math.exp(0.12))
    close(effective_annual_rate(0.12, 12), (1.01)**12 - 1)
    close(periodic_factor(0, 12, 0), 1)
    close(periodic_future_value(100, -0.1, 1, 1), 90)
    close(periodic_present_value(1210, 0.1, 1, 2), 1000)
    close(continuous_present_value(1210, math.log1p(0.1), 2), 1000)
    for m in (1, 2, 4, 12, 365):
        for ear in (-0.3, 0, 1e-12, 0.05, 0.5):
            nominal = nominal_from_effective(ear, m)
            close(effective_annual_rate(nominal, m), ear)
            close(continuous_from_nominal(nominal, m),
                  continuous_from_effective(ear))
    for rate in (-0.3, 0, 1e-12, 0.05, 0.5):
        close(continuous_from_effective(effective_from_continuous(rate)), rate)
    for rate in (-0.05, 0, 0.1):
        for n in (0, 1, 12):
            future = periodic_future_value(1000, rate, 12, n)
            close(periodic_present_value(future, rate, 12, n), 1000)
    rejects(ValueError, periodic_factor, -1, 1, 1)
    rejects(ValueError, periodic_factor, 0.1, 1, -1)
    rejects(TypeError, periodic_factor, 0.1, 1, 1.5)
    rejects(TypeError, positive_frequency, True)
    rejects(ValueError, positive_frequency, 0)
    rejects(TypeError, periods_count, True)
    rejects(ValueError, periods_count, 2**53 + 1)
    rejects(ValueError, positive_frequency, 2**53 + 1)
    rejects(ValueError, nominal_from_effective, -1, 12)
    rejects(ValueError, continuous_future_value, 100, 0.1, -1)
    rejects(ValueError, continuous_present_value, -1, 0.1, 1)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 4.4 reference checks")

if __name__ == "__main__":
    run()
