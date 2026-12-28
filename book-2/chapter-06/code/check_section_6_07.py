"""Reference checks for Section 6.7."""
import math
from collections.abc import Callable
from fractions import Fraction
from typing import Any
from section_6_06 import growing_tail, growing_perpetuity
from section_6_07 import (
    finite, periods, infinite_value, partial_value, exact_tail,
    relative_error, minimum_terms_relative, perpetuity_tail,
    minimum_perpetuity_terms, minimum_terms_absolute, minimum_growing_terms)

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
    for ratio in (-0.875, -0.5, 0., 0.125, 0.5, 0.8, 0.95):
        q = Fraction(ratio)
        for first in (-3, 0, 1, 100):
            prefix, term = Fraction(0), Fraction(first)
            for k in range(21):
                assert partial_value(first, ratio, k) == float(prefix)
                assert exact_tail(first, ratio, k) == float(first/(1-q) - prefix)
                prefix += term
                term *= q
            for budget in (0.001, 0.25, 1., 100.):
                gap = abs(first/(1-q))
                n = 0
                while gap > budget:
                    gap *= abs(q)
                    n += 1
                assert minimum_terms_absolute(first, ratio, budget) == n
        for eps in (0.5, 0.125, 0.01, 1e-6):
            n = minimum_terms_relative(ratio, eps)
            assert abs(q)**n <= eps < abs(q)**(n-1)
    for k in range(1, 65):
        target = 0.5**k
        for eps, expected in ((target, k), (math.nextafter(target, 0.), k+1),
                              (math.nextafter(target, 1.), k)):
            assert minimum_terms_relative(-0.5, eps) == expected
            assert minimum_perpetuity_terms(1, eps) == expected
    for g, r in ((0., 0.05), (0.02, 0.05), (-0.5, -0.25)):
        for eps in (0.1, 0.01, 0.001):
            n = minimum_growing_terms(g, r, eps)
            target_pv = eps * growing_perpetuity(100, g, r)
            assert growing_tail(100, g, r, n) <= target_pv < growing_tail(100, g, r, n-1)


def run() -> None:
    verify_grid()
    assert minimum_growing_terms(0.02, 0.05, 0.01) == 159
    assert minimum_terms_relative(math.nextafter(1., 0.), 0.5) == 6243314768165359
    assert minimum_perpetuity_terms(1e-20, 0.5) == 69314718055994534744
    assert minimum_terms_absolute(0, 2, 1) == 0
    assert partial_value(1, 2, 4) == 15
    assert exact_tail(1e300, 0.5, 1100) == math.ldexp(1e300, -1099)
    assert perpetuity_tail(1e300, 1, 1100) == math.ldexp(1e300, -1100)
    rejects(ValueError, minimum_growing_terms, 0.05, 0.05, 0.01)
    rejects(ValueError, minimum_terms_absolute, 1, 0.5, 0)
    rejects(OverflowError, relative_error, 0.5, 1100)
    close(infinite_value(1, 0.8), 5)
    close(partial_value(1, 0.8, 4), 2.952)
    close(exact_tail(1, 0.8, 4), 2.048)
    close(relative_error(0.8, 4), 0.4096)
    close(partial_value(1, 0.8, 4) + exact_tail(1, 0.8, 4),
          infinite_value(1, 0.8))
    for q in (-0.8, -0.5, 0, 0.1, 0.8, 0.95):
        for n in (0, 1, 2, 5, 20):
            close(partial_value(100, q, n) + exact_tail(100, q, n),
                  infinite_value(100, q))
    assert minimum_terms_relative(0, 0.01) == 1
    assert minimum_terms_relative(0.8, 0.01) == 21
    assert minimum_perpetuity_terms(0.05, 0.01) == 95
    close(perpetuity_tail(100, 0.05, 10), 2000 / 1.05**10)
    for q in (0.1, 0.5, 0.8, 0.99):
        for tolerance in (0.1, 0.01, 1e-6):
            n = minimum_terms_relative(q, tolerance)
            assert Fraction(q)**n <= tolerance < Fraction(q)**(n-1)
    rejects(ValueError, infinite_value, 1, 1)
    rejects(ValueError, infinite_value, 1, -1)
    rejects(ValueError, minimum_terms_relative, 0.8, 0)
    rejects(ValueError, minimum_terms_relative, 0.8, 1)
    rejects(ValueError, perpetuity_tail, 100, 0, 3)
    rejects(ValueError, periods, -1)
    rejects(TypeError, periods, True)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 6.7 reference checks")

if __name__ == "__main__":
    run()
