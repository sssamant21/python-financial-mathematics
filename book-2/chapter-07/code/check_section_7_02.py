"""Reference checks for Section 7.2."""
import math
from collections.abc import Callable
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_7_02 import (
    finite, step, matching_piecewise, threshold_fee, removable, approach, one_sided)

def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-11, abs_tol=1e-10), (a, b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def run() -> None:
    close(step(5), 7)
    close(step(4.999), 2)
    close(step(5.001), 7)
    close(matching_piecewise(2), 3)
    close(threshold_fee(999.99), 5)
    close(threshold_fee(1000), 10)
    close(threshold_fee(1000.01), 10)
    close(removable(2.9), 5.9)
    close(removable(3.1), 6.1)
    rejects(ValueError, removable, 3)
    for left, fl, right, fr in approach(step, 5):
        assert left < 5 < right
        close(fl, 2)
        close(fr, 7)
    for left, fl, right, fr in approach(matching_piecewise, 2):
        assert left < 2 < right
        close(fl, left + 1)
        close(fr, 3*right - 3)
    for left, fl, right, fr in approach(threshold_fee, 1000):
        assert left < 1000 < right
        close(fl, 5)
        close(fr, 10)
    rejects(ValueError, threshold_fee, -1)
    rejects(ValueError, approach, step, 5, (0,))
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    rejects(ValueError, approach, step, 5, (1e-30,))
    rejects(ValueError, approach, lambda x: x, 1e308, (1e308,))
    rejects(ValueError, approach, lambda x: math.nan, 0)
    rejects(OverflowError, matching_piecewise, 1e308)
    rejects(ValueError, one_sided, math.sqrt, 0, "left")
    rejects(ValueError, one_sided, step, 5, "both")
    rejects(ValueError, one_sided, step, 5, "right", (-1,))
    rejects(ValueError, one_sided, removable, 4, "left", (1,))
    for fn, point, below, above in ((step, 5, 2, 7), (threshold_fee, 1000, 5, 10)):
        assert fn(math.nextafter(point, -math.inf)) == below
        assert fn(point) == fn(math.nextafter(point, math.inf)) == above

    checks = 0
    for k in range(1, 41):
        h = Fraction(1, 2**k)
        for side, sign in (("left", -1), ("right", 1)):
            offset = sign*h
            cases = ((step, 5, 2 if sign < 0 else 7),
                     (threshold_fee, 1000, 5 if sign < 0 else 10),
                     (matching_piecewise, 2, 3 + (1 if sign < 0 else 3)*offset),
                     (removable, 3, 6 + offset))
            for function, center, expected in cases:
                row, = one_sided(function, center, side, (float(h),))
                assert row == (float(center + offset), float(expected))
                checks += 1
        assert one_sided(math.sqrt, 0, "right", (float(h*h),)) == [(float(h*h), float(h))]
    assert checks == 320
    print("PASS: 320 exact one-sided samples and 40 square-root endpoint checks")
    print("PASS: Section 7.2 reference checks")

if __name__ == "__main__":
    run()
