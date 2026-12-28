"""Reference checks for Section 6.5."""
import math
from collections.abc import Callable
from itertools import product
from typing import Any
from section_6_04 import annuity_value
from section_6_03 import perpetuity
from section_6_05 import (
    finite, periods, geometric_factor, growing_value, direct_value, growing_perpetuity)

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
    rates = (-0.5, -0.01, 0., 0.05, 0.125)
    for c, g, r, n, kind, timing in product(
            (-100, 0, 25), rates, rates, (0, 1, 2, 3, 8, 12),
            ("pv", "fv"), ("begin", "end")):
        actual = growing_value(c, g, r, n, kind, timing)
        assert actual == direct_value(c, g, r, n, kind, timing)
        if g == 0:
            assert actual == annuity_value(c, r, n, kind, timing)
    for timing in ("begin", "end"):
        for r in (0.01, 0.05, 0.125):
            assert growing_perpetuity(100, 0, r, timing) == perpetuity(100, r, timing)
    for g in (math.nextafter(0.05, 0.), 0.05, math.nextafter(0.05, 1.)):
        x = math.log1p((g - 0.05)/1.05)
        close(100/1.05 * geometric_factor(x, 10**6), growing_value(100, g, 0.05, 10**6))
        for kind, timing in product(("pv", "fv"), ("begin", "end")):
            assert growing_value(100, g, 0.05, 16, kind, timing) == direct_value(
                100, g, 0.05, 16, kind, timing)


def run() -> None:
    verify_grid()
    assert growing_value(100, 0, -0.5, 1100, "fv") == 200
    assert growing_value(1e-300, 0, 1e300, 1, "pv", "begin") == 1e-300
    assert growing_perpetuity(1e-300, 0, 1e300, "begin") == 1e-300
    assert growing_perpetuity(0, 0.1, 0.05) == 0
    assert growing_perpetuity(-100, -0.5, -0.25) == -400
    assert growing_value(100, 0.03, 0.05, 3, "fv") == 324.49
    assert round(growing_value(100, 0.03, 0.05, 3), 4) == 280.3067
    rejects(OverflowError, growing_perpetuity, 1e308, 0, 0.01)
    rejects(OverflowError, growing_value, 100, 0, -0.5, 1100)
    rejects(OverflowError, growing_value, 1, -0.5, -0.5, 1100, "fv")
    rejects(ValueError, growing_value, 0, 0, 0, 0, "pv", "bad")
    pv = 100/1.05 + 103/1.05**2 + 106.09/1.05**3
    close(growing_value(100, 0.03, 0.05, 3), pv)
    close(growing_value(100, 0.03, 0.05, 3, "fv"), pv * 1.05**3)
    close(growing_value(100, 0.04, 0.04, 3), 300/1.04)
    close(growing_value(100, 0.04, 0.04, 3, "fv"), 300 * 1.04**2)
    close(growing_value(100, 0.03, 0.05, 3, "pv", "begin"), pv*1.05)
    close(growing_value(100, 0.03, 0.05, 0), 0)
    close(growing_perpetuity(100, 0.02, 0.05), 100/0.03)
    close(growing_perpetuity(100, 0.02, 0.05, "begin"), 105/0.03)
    for g, r in ((0, 0), (0.03, 0.05), (0.05, 0.03),
                 (-0.02, 0.01), (0.04, 0.04), (0.050000000001, 0.05)):
        for n in (0, 1, 3, 8):
            for kind in ("pv", "fv"):
                for timing in ("end", "begin"):
                    close(growing_value(100, g, r, n, kind, timing),
                          direct_value(100, g, r, n, kind, timing))
    rejects(ValueError, growing_value, 100, -1, 0.05, 3)
    rejects(ValueError, growing_value, 100, 0.02, -1, 3)
    rejects(ValueError, growing_value, 100, 0.02, 0.05, 3, "bad")
    rejects(ValueError, growing_perpetuity, 100, 0.05, 0.05)
    rejects(ValueError, growing_perpetuity, 100, 0.06, 0.05)
    rejects(TypeError, periods, True)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 6.5 reference checks")

if __name__ == "__main__":
    run()
