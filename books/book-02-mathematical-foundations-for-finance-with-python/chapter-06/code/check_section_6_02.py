"""Reference checks for Section 6.2."""
import math
from fractions import Fraction
from collections.abc import Callable
from typing import Any
from section_6_01 import future_value
from section_6_02 import (
    finite, periods, geometric_sum, rate_geometric_sum,
    balance_closed, balance_iterative)

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float, rel_tol: float = 1e-11, abs_tol: float = 1e-10) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(error: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def verify_sums() -> None:
    for ratio in (-2., -1., -0.5, 0., 0.5, math.nextafter(1., 0.), 1.,
                  math.nextafter(1., 2.), 1.02, 2.):
        q = Fraction(ratio)
        total, term = Fraction(0), Fraction(1)
        for n in range(33):
            assert geometric_sum(ratio, n) == float(total)
            total += term
            term *= q
    for rate in (-0.5, -0.125, 0., 0.125, 0.5):
        for cash in (-100, 0, 25):
            for n in range(17):
                for timing in ("end", "begin"):
                    payment = cash if timing == "end" else cash*(1+rate)
                    expected = future_value(500, [rate]*n, [payment]*n)
                    assert balance_closed(500, rate, cash, n, timing) == expected
                    assert balance_iterative(500, rate, cash, n, timing) == expected


def verify_range() -> None:
    for q in (1e200, -1e200):
        assert geometric_sum(q, 2) == q
    for rate in (1e-16, -1e-16):
        n = 1_000_000
        target = n + math.comb(n, 2)*rate + math.comb(n, 3)*rate**2
        actual = rate_geometric_sum(rate, n)
        assert abs(actual-target) <= math.ulp(target)
        close(math.expm1(n*math.log1p(rate))/rate, actual, rel_tol=1e-15)
    for fn in (balance_closed, balance_iterative):
        assert fn(1, 1, -1, 1100) == 1
        assert fn(2, 1, -1, 1100, "begin") == 2
        assert fn(1e16, 1e-16, -1e16, 1) == 1
        assert fn(1e300, -0.5, 0, 1100) == math.ldexp(1e300, -1100)
        assert fn(1e-300, 1, 0, 1100) == math.ldexp(1e-300, 1100)
        rejects(OverflowError, fn, 1, -0.5, 0, 1100)
    assert geometric_sum(-0.5, 100_001) == 2/3
    rejects(OverflowError, geometric_sum, 2, 1100)


def run() -> None:
    verify_sums()
    verify_range()
    close(geometric_sum(2, 5), 31)
    close(geometric_sum(1, 4), 4)
    close(geometric_sum(0.5, 3), 1.75)
    close(geometric_sum(1.02, 3), 3.0604)
    close(geometric_sum(-0.5, 4), 0.625)
    close(geometric_sum(100, 0), 0)
    close(rate_geometric_sum(0, 4), 4)
    close(rate_geometric_sum(0.02, 3), 3.0604)
    close(balance_closed(1000, 0.02, 100, 3), 1367.248)
    close(balance_closed(1000, 0.02, 100, 3, "begin"), 1373.3688)
    close(balance_closed(1000, 0, 100, 3), 1300)
    close(balance_closed(1000, 0.02, 100, 0), 1000)
    for rate in (-0.5, -0.01, 0, 1e-12, 0.02, 0.1):
        for n in (0, 1, 2, 5, 12):
            for timing in ("end", "begin"):
                close(balance_closed(500, rate, 25, n, timing),
                      balance_iterative(500, rate, 25, n, timing))
    assert rate_geometric_sum(1e-12, 100) == 100.00000000495
    rejects(ValueError, rate_geometric_sum, -1, 2)
    rejects(ValueError, periods, -1)
    rejects(TypeError, periods, True)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    rejects(ValueError, balance_closed, 100, 0.01, 10, 2, "bad")
    print("PASS: Section 6.2 reference checks")

if __name__ == "__main__":
    run()
