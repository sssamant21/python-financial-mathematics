"""Reference checks for Section 6.8."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from typing import Any
from section_6_06 import growing_perpetuity, level_perpetuity
from section_6_08 import (
    finite, periods, annuity_value, growing_value, direct_value)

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
    rates = (-0.5, -0.02, -1e-12, -1e-16, 0., 1e-16, 1e-12, 0.05)
    for c, r, g, n in product((-100, 0, 250), rates, (-0.1, 0., 0.02), (0, 1, 3, 8, 16)):
        for timing in ("end", "begin"):
            pv = growing_value(c, g, r, n, "pv", timing)
            fv = growing_value(c, g, r, n, "fv", timing)
            assert pv == direct_value(c, g, r, n, "pv", timing)
            assert fv == direct_value(c, g, r, n, "fv", timing)
            close(fv, float(Fraction(pv) * (1 + Fraction(r))**n))
            if g == 0:
                assert pv == annuity_value(c, r, n, "pv", timing)
                assert fv == annuity_value(c, r, n, "fv", timing)
        for kind in ("pv", "fv"):
            end = growing_value(c, g, r, n, kind, "end")
            begin = growing_value(c, g, r, n, kind, "begin")
            close(begin, float(Fraction(end) * (1 + Fraction(r))))


def run() -> None:
    verify_grid()
    assert growing_perpetuity(100, -0.1, 0) == 1000
    rejects(ValueError, level_perpetuity, 100, 0)
    rejects(ValueError, growing_perpetuity, 100, 0.02, 0)
    for rate in (-1e-16, 1e-16):
        n = 1_000_000
        x = n * math.log1p(rate)
        for kind, ref in (("pv", -math.expm1(-x)/rate), ("fv", math.expm1(x)/rate)):
            actual = annuity_value(1, rate, n, kind)
            assert actual != n and abs(actual - ref) <= 2 * math.ulp(ref)
    for fn in (direct_value, growing_value):
        assert fn(0, 1, 0, 1100) == 0
        assert fn(1e-300, 1, 0, 1100) == math.ldexp(1e-300, 1100)
        assert fn(100, 0, -0.5, 1100, "fv") == 200
        assert fn(1e-300, 0, 1e300, 1, "pv", "begin") == 1e-300
        rejects(OverflowError, fn, 1e308, 1, 0, 2)
        rejects(OverflowError, fn, 1e-300, 0, 1e300, 1)
        rejects(ValueError, fn, 0, -1, 0, 0)
        rejects(ValueError, fn, 0, 0, 0, 0, "bad")
    for timing in ("end", "begin"):
        for kind in ("pv", "fv"):
            close(annuity_value(250, 0, 8, kind, timing), 2000)
            close(growing_value(100, 0, 0, 3, kind, timing), 300)
    close(growing_value(100, 0.02, 0, 3), 306.04)
    close(growing_value(100, -0.1, 0, 3), 271)
    close(annuity_value(100, 0.02, 3, "fv"), 306.04)
    for r in (-0.5, -0.02, 0, 1e-12, 0.02, 0.05):
        for g in (-0.1, 0, 0.02, r):
            for n in (0, 1, 3, 8):
                for kind in ("pv", "fv"):
                    for timing in ("end", "begin"):
                        close(growing_value(100, g, r, n, kind, timing),
                              direct_value(100, g, r, n, kind, timing))
        for n in (0, 1, 3, 8):
            for kind in ("pv", "fv"):
                for timing in ("end", "begin"):
                    close(annuity_value(100, r, n, kind, timing),
                          direct_value(100, 0, r, n, kind, timing))
    rejects(ValueError, annuity_value, 100, -1, 3)
    rejects(ValueError, growing_value, 100, -1, 0, 3)
    rejects(ValueError, annuity_value, 100, 0, 3, "bad")
    rejects(ValueError, growing_value, 100, 0, 0, 3, "pv", "bad")
    rejects(ValueError, periods, -1)
    rejects(TypeError, periods, True)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 6.8 reference checks")

if __name__ == "__main__":
    run()
