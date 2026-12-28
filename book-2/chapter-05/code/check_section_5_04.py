"""Reference checks for Section 5.4."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from typing import Any

from section_5_03 import constant_rate_path
from section_5_04 import (
    finite, periods_value, annuity_factor, closed_balance,
    iterative_balance, variable_closed_balance)

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float, rel: float = 1e-11, absolute: float = 1e-10) -> None:
    assert math.isclose(a, b, rel_tol=rel, abs_tol=absolute), (a, b)

def rejects(error: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def check_rational_paths() -> None:
    for rate, payment, timing in product((-0.25, 0., 0.125, 0.5), (-75, 0, 100), ("end", "begin")):
        path, _ = constant_rate_path(500, rate, [payment] * 12, timing)
        expected = Fraction(500)
        for n in range(13):
            actual = closed_balance(500, rate, payment, n, timing)
            assert actual == float(expected)
            close(actual, path[n])
            expected += (expected + (payment if timing == "begin" else 0)) * Fraction(rate) + payment

    for rates in product((-0.25, 0., 0.125), repeat=3):
        for flows in product((-75, 0, 100), repeat=3):
            expected = Fraction(500)
            for rate, cash in zip(rates, flows):
                expected += expected * Fraction(rate) + cash
            assert variable_closed_balance(500, rates, flows) == float(expected)


def check_range() -> None:
    assert closed_balance(1, 1, -1, 1100) == 1
    assert closed_balance(2, 1, -1, 1100, "begin") == 2
    for b, i, shift in [(1e-300, 1., 1100), (1e300, -0.5, -1100)]:
        target = math.ldexp(b, shift)
        assert closed_balance(b, i, 0, 1100) == target
        assert variable_closed_balance(b, [i]*1100, [0]*1100) == target
    for rate in (1e-16, -1e-16):
        assert closed_balance(1e16, rate, -1e16, 1) == rate * 1e16
        assert variable_closed_balance(1e16, [rate], [-1e16]) == rate * 1e16
        # Use a binomial expansion through the second correction.
        n = 1_000_000
        target = n + math.comb(n, 2)*rate + math.comb(n, 3)*rate**2
        assert abs(annuity_factor(rate, n) - target) <= math.ulp(target)
    rejects(OverflowError, closed_balance, 1, 1, 0, 1100)
    rejects(OverflowError, closed_balance, 1, -0.5, 0, 1100)
    rejects(OverflowError, annuity_factor, 1, 1100)


def run() -> None:
    check_rational_paths()
    check_range()
    close(closed_balance(1000, 0.02, 100, 3), 1367.248)
    close(closed_balance(1000, 0.02, 100, 3, "begin"), 1373.3688)
    close(annuity_factor(0.02, 3), 3.0604)
    close(annuity_factor(0, 3), 3)
    close(annuity_factor(0.02, 0), 0)
    close(closed_balance(1000, 0, 100, 3), 1300)
    close(closed_balance(1000, 0, 100, 3, "begin"), 1300)
    close(closed_balance(1000, -0.1, -50, 4),
          iterative_balance(1000, (-0.1,)*4, (-50,)*4))
    for n in range(0, 12):
        for rate in (-0.2, 0, 1e-12, 0.03, 0.2):
            for timing in ("end", "begin"):
                close(closed_balance(500, rate, 75, n, timing),
                      iterative_balance(500, (rate,)*n, (75,)*n, timing))
    rates = (0.01, -0.02, 0.03)
    payments = (100, 0, -50)
    close(variable_closed_balance(1000, rates, payments),
          iterative_balance(1000, rates, payments))
    close(variable_closed_balance(1000, (), ()), 1000)
    close(variable_closed_balance(1000, (0.01,), (100,)), 1110)
    rejects(ValueError, closed_balance, 1000, -1, 100, 3)
    rejects(ValueError, closed_balance, 1000, 0.01, 100, -1)
    rejects(ValueError, closed_balance, 1000, 0.01, 100, 2, "invalid")
    rejects(ValueError, iterative_balance, 1000, (0.01,), (100, 100))
    rejects(ValueError, variable_closed_balance, 1000, (0.01,), (100, 100))
    rejects(TypeError, periods_value, True)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 5.4 reference checks")

if __name__ == "__main__":
    run()
