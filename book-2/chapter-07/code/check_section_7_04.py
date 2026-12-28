"""Reference checks for Section 7.4."""
import math
from collections.abc import Callable
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_7_04 import (
    finite, rational, reciprocal, steady_state, balance,
    iterative_balance, perpetuity, tail)

def close(a: float, b: float, rel_tol: float = 1e-10, abs_tol: float = 1e-9) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(error: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def run() -> None:
    for x in (-1000, -10, -1, -0.5, 0, 0.5, 1, 10, 1000):
        close(rational(x), (4*x*x+3*x+1)/(2*x*x+7))
    close(rational(1e100), 2)
    close(rational(-1e100), 2)
    close(reciprocal(1), -1)
    close(reciprocal(3), 1)
    rejects(ValueError, reciprocal, 2)
    close(steady_state(100, 50, 0.9), 500)
    for initial, contribution, multiplier in (
        (100, 50, 0.9), (100, 50, 0), (-20, -5, 0.5),
        (10, 2, 1), (10, 2, 1.05), (-1000, 50, 1.05)
    ):
        for n in (0, 1, 2, 5, 10, 30):
            close(balance(initial, contribution, multiplier, n),
                  iterative_balance(initial, contribution, multiplier, n))
    close(balance(100, 50, 0.9, 1000), 500)
    close(balance(-1000, 50, 1.05, 100), -1000)
    close(perpetuity(100, 0.02, 0.06), 2500)
    close(perpetuity(100, 0, 0.05), 2000)
    close(tail(100, 0.02, 0.06, 0), 2500)
    close(tail(100, 0.02, 0.06, 10), 2500*(1.02/1.06)**10)
    rejects(ValueError, perpetuity, 100, 0.06, 0.06)
    rejects(ValueError, perpetuity, 100, 0.08, 0.06)
    rejects(ValueError, steady_state, 100, 50, 1)
    rejects(ValueError, balance, 100, 50, -0.5, 5)
    rejects(TypeError, balance, 100, 50, 0.9, True)
    rejects(ValueError, balance, 100, 50, 0.9, -1)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    for sign in (-1, 1):
        for k in range(309):
            x = sign * 10**k
            expected = Fraction(4*x*x+3*x+1, 2*x*x+7)
            assert math.isclose(rational(x), float(expected), rel_tol=1e-15)
    for b in (-1000, 0, 1, 100):
        for c in (-5, 0, 50):
            for q in (0, 0.5, 0.9, math.nextafter(1, 0), 1, math.nextafter(1, 2), 1.05, 2):
                for count in (0, 1, 2, 5, 10, 30, 100):
                    assert balance(b, c, q, count) == iterative_balance(b, c, q, count)
    assert balance(-1000, 50, 1.05, 1000) == -1000
    assert balance(1, -1, 2, 2000) == 1
    assert balance(1, 50, math.nextafter(1, 0), 0) == 1
    assert balance(100, 50, 0.9, 1000000) == 500
    assert tail(0, 2, 0, 1000) == 0
    rejects(OverflowError, steady_state, 0, 1e308, 0.9)
    rejects(OverflowError, balance, 1, 0, 2, 2000)
    rejects(OverflowError, tail, 1, 0, 1, 2000)
    rejects(TypeError, iterative_balance, 1, 1, 1, True)
    for first in (-100, 0, 100):
        for growth, rate in ((-0.1, -0.05), (0, 0.05), (0.02, 0.06)):
            d = 1 + Fraction(str(rate))
            cash = Fraction(first)
            pv = Fraction(0)
            for n in range(41):
                close(float(pv) + tail(first, growth, rate, n), perpetuity(first, growth, rate))
                pv += cash / d**(n+1)
                cash *= 1 + Fraction(str(growth))
    print("PASS: 618 rational comparisons, 672 recurrence checks, 369 tail identities")
    print("PASS: Section 7.4 reference checks")

if __name__ == "__main__":
    run()
