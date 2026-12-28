"""Reference checks for Section 7.3."""
import math
from collections.abc import Callable
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_7_03 import (
    finite, removable, jump, reciprocal, oscillating,
    threshold_fee, continuous_kink, annuity_factor, approach)

def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-11, abs_tol=1e-10), (a, b)

def rejects(error: type[Exception], function: Callable[..., object], *args: object) -> None:
    try:
        function(*args)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def run() -> None:
    close(removable(2.9), 5.9)
    close(removable(3.1), 6.1)
    rejects(ValueError, removable, 3)
    close(removable(3, True), 6)
    close(jump(4.999), 2)
    close(jump(5), 7)
    close(jump(5.001), 7)
    close(reciprocal(1.5), -2)
    close(reciprocal(2.5), 2)
    rejects(ValueError, reciprocal, 2)
    close(oscillating(1), math.sin(1))
    rejects(ValueError, oscillating, 0)
    close(threshold_fee(999), 5)
    close(threshold_fee(1000), 10)
    close(continuous_kink(999), 0)
    close(continuous_kink(1000), 0)
    close(continuous_kink(1100), 1)
    for left, fl, right, fr in approach(jump, 5):
        assert left < 5 < right
        close(fl, 2)
        close(fr, 7)
    for left, fl, right, fr in approach(removable, 3):
        close(fl, left+3)
        close(fr, right+3)
    for n in (0, 1, 5, 12):
        for r in (-0.5, -0.01, 0, 1e-12, 0.01, 0.05):
            expected = math.fsum((1+r)**k for k in range(n))
            close(annuity_factor(r, n), expected)
    rejects(ValueError, annuity_factor, -1, 5)
    rejects(ValueError, annuity_factor, 0, -1)
    rejects(TypeError, annuity_factor, 0, True)
    rejects(ValueError, threshold_fee, -1)
    rejects(ValueError, continuous_kink, -1)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    rejects(ValueError, approach, jump, 5, (0,))
    rejects(TypeError, removable, 3, 1)
    rejects(ValueError, approach, jump, 5, (1e-30,))
    rejects(ValueError, approach, lambda x: x, 1e308, (1e308,))
    rejects(ValueError, approach, lambda x: math.nan, 0)
    rejects(OverflowError, oscillating, math.ulp(0.0))
    assert annuity_factor(1e200, 2) == 1e200
    rejects(OverflowError, annuity_factor, 1e200, 3)
    for k in range(1, 41):
        h = 2.0**(-k)
        assert reciprocal(2-h) == -2**k
        assert reciprocal(2+h) == 2**k
        assert removable(3-h) == 6-h
        assert removable(3+h) == 6+h
        assert jump(5-h) == 2 and jump(5+h) == 7
        assert threshold_fee(1000-h) == 5 and threshold_fee(1000+h) == 10
        assert continuous_kink(1000-h) == 0
        close(continuous_kink(1000+h)/h, 0.01)
    for k in range(100):
        x = 1 / (math.pi/2 + 2*math.pi*k)
        y = 1 / (3*math.pi/2 + 2*math.pi*k)
        for t, target in ((x, 1), (y, -1), (-x, -1), (-y, 1)):
            close(oscillating(t), target)
    for i in range(-7, 9):
        exact = Fraction(0)
        for count in range(33):
            assert math.isclose(annuity_factor(i/8, count), float(exact), rel_tol=2e-14)
            exact += Fraction(8+i, 8)**count
    print("PASS: 40 boundary scales, 400 oscillation samples, 528 rational comparisons")
    print("PASS: Section 7.3 reference checks")

if __name__ == "__main__":
    run()
