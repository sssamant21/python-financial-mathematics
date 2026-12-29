"""Reference checks for Section 5.6."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from typing import Any

from section_5_05 import deviation_balance
from section_5_06 import (
    finite, nonnegative_int, classify, equilibrium, deviation,
    periods_to_tolerance, half_life, shock_effect)

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float | None, b: float) -> None:
    assert a is not None
    assert math.isclose(a, b, rel_tol=1e-11, abs_tol=1e-10), (a, b)

def rejects(error: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def boundaries() -> None:
    for q, start, eps in product((-0.875, -0.5, 0., 0.25, 0.5, 0.9),
                                 (-400, 0, 1, 8), (0.125, 1., 8., 10.)):
        gap = Fraction(abs(start))
        n = 0
        while gap > eps:
            gap *= Fraction(abs(q))
            n += 1
        assert periods_to_tolerance(q, start, eps) == n
    for factor in (-2., -1., -0.5, 0., 0.5, 1., 1.5):
        gap = Fraction(20)
        for n in range(13):
            assert deviation(factor, 20, n) == float(gap)
            assert shock_effect(factor, 20, 2, n + 2) == float(gap)
            if factor > 0:
                a = deviation_balance(120, factor - 1, 5, n)
                b = deviation_balance(100, factor - 1, 5, n)
                assert a - b == float(gap)
            gap *= Fraction(factor)
    assert periods_to_tolerance(0.5, 1e300, 1e-300) == 1994
    assert periods_to_tolerance(0.8, 10, 8) == 2
    assert periods_to_tolerance(math.nextafter(1., 0.), 1, 0.5) == 6243314768165359
    assert deviation(2, 0, 1100) == 0
    assert deviation(0.5, 1e300, 1100) == math.ldexp(1e300, -1100)
    assert shock_effect(2, 1e-300, 1, 1101) == math.ldexp(1e-300, 1100)
    rejects(OverflowError, shock_effect, 2, 1e308, 1, 2)
    rejects(OverflowError, equilibrium, -2, 5e-324)
    assert abs(deviation(0.9, -400, 35)) > 10 >= abs(deviation(0.9, -400, 36))
    close(500 + deviation(0.9, -400, 3), 208.4)


def run() -> None:
    boundaries()
    assert classify(0.9, 50) == "attracting"
    assert classify(1.1, -100) == "repelling"
    assert classify(-1, 50) == "oscillatory_neutral"
    assert classify(1, 0) == "neutral"
    assert classify(1, 50) == "no_fixed_point"
    close(equilibrium(0.9, 50), 500)
    close(equilibrium(1.02, -100), 5000)
    assert equilibrium(1, 50) is None
    close(deviation(0.9, -400, 3), -400*0.9**3)
    close(deviation(0.8, 20, 5), 6.5536)
    assert periods_to_tolerance(0.9, -400, 10) == 36
    assert periods_to_tolerance(0.8, 10, 10) == 0
    assert periods_to_tolerance(0, 10, 1) == 1
    assert periods_to_tolerance(0.5, 8, 1) == 3
    close(half_life(0.9), math.log(0.5)/math.log(0.9))
    close(shock_effect(1.02, 100, 2, 5), 106.1208)
    close(shock_effect(1.02, 100, 2, 1), 0)
    close(shock_effect(1.02, 100, 2, 2), 100)
    rejects(ValueError, periods_to_tolerance, 1, 10, 1)
    rejects(ValueError, periods_to_tolerance, 0.5, 10, 0)
    rejects(ValueError, half_life, 1)
    rejects(ValueError, shock_effect, 1.02, 100, 0, 5)
    rejects(TypeError, nonnegative_int, True, "periods")
    rejects(TypeError, finite, True, "q")
    rejects(ValueError, finite, float("nan"), "q")
    print("PASS: Section 5.6 reference checks")

if __name__ == "__main__":
    run()
