"""Reference checks for Section 6.6."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from typing import Any
from section_6_04 import annuity_value
from section_6_05 import growing_value
from section_6_06 import (
    finite, periods, level_perpetuity, growing_perpetuity,
    deferred_level, deferred_growing, level_tail, growing_tail,
    finite_level_pv, finite_growing_pv)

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
    rates = (-0.5, -0.125, 0., 0.05, 0.25)
    for payment, r, n in product((-100, 0, 25), rates, range(13)):
        level = finite_level_pv(payment, r, n)
        assert level == annuity_value(payment, r, n)
        if r > 0:
            close(level + level_tail(payment, r, n), level_perpetuity(payment, r))
        for g in rates:
            prefix = finite_growing_pv(payment, g, r, n)
            assert prefix == growing_value(payment, g, r, n)
            if r <= g:
                continue
            d, h = 1 + Fraction(r), 1 + Fraction(g)
            total = payment / (d - h)
            paid = sum((payment * h**k / d**(k+1) for k in range(n)), Fraction(0))
            assert growing_tail(payment, g, r, n) == float(total - paid)
            assert deferred_growing(payment, g, r, n) == float(total / d**n)


def run() -> None:
    verify_grid()
    close(deferred_growing(110.40808032, 0.02, 0.05, 5), 2883.58733067571)
    close(finite_growing_pv(100, 0.02, 0.05, 5), 449.746002657623)
    assert finite_level_pv(100, 0, 3) == 300
    assert finite_growing_pv(1, 1, 1, 1100) == 550
    assert deferred_growing(0, -0.75, -0.5, 1100) == 0
    assert level_tail(1e300, 1, 1100) == math.ldexp(1e300, -1100)
    assert growing_tail(1e300, 0, 1, 1100) == math.ldexp(1e300, -1100)
    close(growing_tail(1, 0, 1e-16, 10**16), 1e16 / math.e)
    assert growing_tail(0, 0.05, 0.05, 1) == 0
    rejects(ValueError, growing_tail, 1, 0.05, 0.05, 0)
    rejects(ValueError, deferred_growing, 1, 0.06, 0.05, 1)
    rejects(ValueError, finite_level_pv, 100, -1, 3)
    rejects(OverflowError, growing_tail, 1, 0, 1, 1100)
    rejects(OverflowError, deferred_growing, 1, -0.75, -0.5, 1100)
    close(level_perpetuity(100, 0.05), 2000)
    close(level_perpetuity(100, 0.05, "begin"), 2100)
    close(deferred_level(100, 0.05, 0), 2000)
    close(deferred_level(100, 0.05, 3), 2000 / 1.05**3)
    close(level_tail(100, 0.05, 10), 2000 / 1.05**10)
    close(growing_perpetuity(100, 0.02, 0.05), 100 / 0.03)
    close(deferred_growing(100, 0.02, 0.05, 3),
          (100 / 0.03) / 1.05**3)
    close(growing_tail(100, 0.02, 0.05, 5),
          (100 / 0.03) * (1.02 / 1.05)**5)
    for n in (0, 1, 3, 10, 25):
        close(finite_level_pv(100, 0.05, n) +
              level_tail(100, 0.05, n),
              level_perpetuity(100, 0.05))
        close(finite_growing_pv(100, 0.02, 0.05, n) +
              growing_tail(100, 0.02, 0.05, n),
              growing_perpetuity(100, 0.02, 0.05))
    close(growing_perpetuity(0, 0.05, 0.05), 0)
    rejects(ValueError, level_perpetuity, 100, 0)
    rejects(ValueError, level_perpetuity, 100, 0.05, "bad")
    rejects(ValueError, growing_perpetuity, 100, 0.05, 0.05)
    rejects(ValueError, growing_perpetuity, 100, 0.06, 0.05)
    rejects(ValueError, growing_perpetuity, 100, -1, 0.05)
    rejects(ValueError, periods, -1)
    rejects(TypeError, periods, True)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 6.6 reference checks")

if __name__ == "__main__":
    run()
