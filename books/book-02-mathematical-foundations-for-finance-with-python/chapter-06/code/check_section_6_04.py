"""Reference checks for Section 6.4."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from typing import Any
from section_6_02 import balance_closed
from section_6_04 import (
    finite, periods, annuity_factor, annuity_value,
    payment_for_present_value, direct_value)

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

def verify_grid() -> None:
    for rate, n, timing in product((-0.5, -0.01, -1e-16, 0., 1e-16, 0.02, 0.5),
                                   range(13), ("end", "begin")):
        q = 1 + Fraction(rate)
        for c in (-100, 0, 25):
            pv = annuity_value(c, rate, n, "pv", timing)
            fv = annuity_value(c, rate, n, "fv", timing)
            assert pv == direct_value(c, rate, n, "pv", timing)
            assert fv == direct_value(c, rate, n, "fv", timing)
            assert fv == balance_closed(0, rate, c, n, timing)
            close(float(Fraction(pv) * q**n), fv)
            if n:
                close(payment_for_present_value(pv, rate, n, timing), c)


def verify_range() -> None:
    assert round(annuity_value(100, 0.02, 3), 4) == 288.3883
    assert round(annuity_value(100, 0.02, 3, "pv", "begin"), 4) == 294.1561
    assert annuity_value(0, 1, 1100, "fv") == 0
    assert annuity_value(1e-300, 1e300, 1, "pv", "begin") == 1e-300
    assert annuity_value(1e-300, 1, 1100, "fv") == math.ldexp(1e-300, 1100)
    assert payment_for_present_value(1e300, -0.5, 1100) == math.ldexp(1e300, -1101)
    for rate in (-1e-16, 1e-16):
        x = 1_000_000 * math.log1p(rate)
        for kind, expected in (("pv", -math.expm1(-x)/rate), ("fv", math.expm1(x)/rate)):
            assert abs(annuity_factor(rate, 1_000_000, kind)-expected) <= 2*math.ulp(expected)
    rejects(ValueError, payment_for_present_value, 0, 0.02, 0)
    rejects(OverflowError, annuity_factor, 1, 1100, "fv")
    rejects(OverflowError, annuity_value, 1e-300, 1e300, 1, "pv")


def run() -> None:
    verify_grid()
    verify_range()
    close(annuity_factor(0, 3), 3)
    close(annuity_factor(0, 3, "fv"), 3)
    close(annuity_value(100, 0.02, 3, "fv"), 306.04)
    close(annuity_value(100, 0.02, 3, "fv", "begin"), 312.1608)
    close(annuity_value(100, 0, 3, "pv"), 300)
    close(annuity_value(100, 0, 3, "fv", "begin"), 300)
    close(annuity_value(100, 0.02, 0), 0)
    close(annuity_value(100, 0.02, 3, "fv"),
          annuity_value(100, 0.02, 3, "pv") * 1.02**3)
    for rate in (-0.5, -0.01, 0, 1e-12, 0.02, 0.1):
        for n in (0, 1, 2, 5, 12):
            for kind in ("pv", "fv"):
                for timing in ("end", "begin"):
                    close(annuity_value(100, rate, n, kind, timing),
                          direct_value(100, rate, n, kind, timing))
    for timing in ("end", "begin"):
        for rate in (0, 0.02, 1e-12):
            payment = payment_for_present_value(1000, rate, 12, timing)
            close(annuity_value(payment, rate, 12, "pv", timing), 1000)
    rejects(ValueError, annuity_value, 100, -1, 3)
    rejects(ValueError, annuity_value, 100, 0.02, 3, "bad")
    rejects(ValueError, annuity_value, 100, 0.02, 3, "pv", "bad")
    rejects(ValueError, payment_for_present_value, 1000, 0.02, 0)
    rejects(TypeError, periods, True)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 6.4 reference checks")

if __name__ == "__main__":
    run()
