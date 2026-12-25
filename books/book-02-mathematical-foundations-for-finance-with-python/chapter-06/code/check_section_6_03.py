"""Reference checks for Section 6.3."""
import math
from fractions import Fraction
from collections.abc import Callable
from typing import Any
from section_6_03 import (
    finite, nonnegative_int, geometric_partial, geometric_infinite,
    geometric_remainder, perpetuity, perpetuity_tail)

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-11, abs_tol=1e-10), (a, b)

def rejects(error: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def verify_series() -> None:
    for ratio in (math.nextafter(-1., 0.), -0.75, -0.5, 0., 1e-20, 0.5, 0.8,
                  math.nextafter(1., 0.)):
        q = Fraction(ratio)
        partial, term = Fraction(0), Fraction(1)
        for n in range(33):
            assert geometric_partial(ratio, n) == float(partial)
            for first in (-7, 0, 1, 100):
                total = first / (1 - q)
                tail = total - first*partial
                if tail and float(tail) == 0:
                    rejects(OverflowError, geometric_remainder, ratio, n, first)
                else:
                    assert geometric_remainder(ratio, n, first) == float(tail)
            partial += term
            term *= q
    for q_bad in (-2., math.nextafter(-1., -2.), -1., 1., math.nextafter(1., 2.), 2.):
        rejects(ValueError, geometric_infinite, q_bad)
        rejects(ValueError, geometric_remainder, q_bad, 1)
        assert geometric_remainder(q_bad, 3, 0) == 0


def verify_payments() -> None:
    for payment in (-100, 0, 1, 100):
        for rate in (1e-16, 0.01, 0.05, 0.125, 1.):
            r = Fraction(rate)
            total = payment / r
            assert perpetuity(payment, rate) == float(total)
            assert perpetuity(payment, rate, "begin") == float(total + payment)
            prefix = Fraction(0)
            for n in range(21):
                assert perpetuity_tail(payment, rate, n) == float(total - prefix)
                prefix += payment / (1 + r)**(n+1)
    assert geometric_remainder(0.5, 1100, 1e300) == math.ldexp(1e300, -1099)
    assert perpetuity_tail(1e300, 1, 1100) == math.ldexp(1e300, -1100)
    assert perpetuity(1e-300, 1e300, "begin") == 1e-300
    close(perpetuity_tail(1, 1e-16, 10**16), 1e16/math.e)
    close(geometric_remainder(-0.999, 10001), (-0.999)**10001 / 1.999)
    rejects(OverflowError, geometric_infinite, 0.9, 1e308)
    rejects(OverflowError, perpetuity_tail, 1, 1, 1100)
    rejects(ValueError, perpetuity_tail, 1, 0, 1)
    rejects(ValueError, perpetuity_tail, 1, 0.1, -1)


def run() -> None:
    verify_series()
    verify_payments()
    close(geometric_infinite(0.6), 2.5)
    close(geometric_infinite(0.8), 5)
    close(geometric_partial(0.8, 4), 2.952)
    close(geometric_remainder(0.8, 4), 2.048)
    close(geometric_partial(0.8, 4) +
          geometric_remainder(0.8, 4), geometric_infinite(0.8))
    close(geometric_infinite(-0.5), 2/3)
    close(geometric_remainder(-0.5, 3), -0.5**3 / 1.5)
    close(geometric_infinite(2, 0), 0)
    close(geometric_partial(1, 0), 0)
    close(geometric_partial(1, 4), 4)
    close(perpetuity(100, 0.05), 2000)
    close(perpetuity(100, 0.05, "begin"), 2100)
    close(perpetuity_tail(100, 0.05, 0), 2000)
    close(perpetuity_tail(100, 0.05, 10), 2000/(1.05**10))
    close(perpetuity(100, 0.05) - perpetuity_tail(100, 0.05, 10),
          100 * (1 - (1.05**-10)) / 0.05)
    rejects(ValueError, geometric_infinite, 1)
    rejects(ValueError, geometric_infinite, -1)
    rejects(ValueError, geometric_infinite, 1.01)
    rejects(ValueError, perpetuity, 100, 0)
    rejects(ValueError, perpetuity, 100, -0.01)
    rejects(ValueError, perpetuity, 100, 0.05, "bad")
    rejects(TypeError, nonnegative_int, True, "terms")
    rejects(ValueError, nonnegative_int, -1, "terms")
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    print("PASS: Section 6.3 reference checks")

if __name__ == "__main__":
    run()
