"""Reference checks for Section 7.1."""
import math
from collections.abc import Callable
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_7_01 import (
    finite, removable, modified, approach_table, annuity_factor, direct_factor)

def close(a: float, b: float, rel_tol: float = 1e-11, abs_tol: float = 1e-10) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError(f"expected {exc.__name__}")

def run() -> None:
    for x in (1, 1.9, 1.99, 2.01, 2.1, 3):
        close(removable(x), x+2)
        close(modified(x), x+2)
    close(modified(2), 100)
    rejects(ValueError, removable, 2)
    for left, fl, right, fr in approach_table(2):
        assert left < 2 < right
        close(fl, left+2)
        close(fr, right+2)
    for n in (0, 1, 3, 5, 12):
        for r in (-0.5, -0.01, 0, 1e-12, 1e-8, 0.01, 0.05):
            close(annuity_factor(r, n), direct_factor(r, n))
    close(annuity_factor(0, 5), 5)
    close(annuity_factor(1e-10, 5), 5, rel_tol=1e-9)
    rejects(ValueError, annuity_factor, -1, 5)
    rejects(ValueError, annuity_factor, 0, -1)
    rejects(TypeError, annuity_factor, 0, True)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    rejects(ValueError, approach_table, 2, (0,))
    rejects(ValueError, approach_table, 3, (1,))
    rejects(ValueError, approach_table, 2, (1e-20,))
    rejects(ValueError, approach_table, 1e308, (1e308,))
    for fn in (annuity_factor, direct_factor):
        rejects(TypeError, fn, 0, True)
        rejects(ValueError, fn, -1, 0)
        rejects(OverflowError, fn, 1e200, 3)
        assert fn(1e200, 2) == 1e200
        for rate in (-1e-16, 1e-16):
            # The omitted quadratic and higher terms sum to less than 2e-15.
            expected = 1_000_000 + 499_999_500_000 * rate
            assert abs(fn(rate, 1_000_000) - expected) <= 2*math.ulp(expected)
    checks = 0
    for i in range(-7, 9):
        exact = Fraction(0)
        for count in range(33):
            for fn in (annuity_factor, direct_factor):
                close(fn(i/8, count), float(exact), rel_tol=2e-14, abs_tol=0)
                checks += 1
            exact += Fraction(8+i, 8)**count
    assert checks == 1056
    print(f"PASS: {checks} rational comparisons and four million-period checks")
    print("PASS: Section 7.1 reference checks")

if __name__ == "__main__":
    run()
