"""Reference and boundary checks for Chapter 6 final assessment."""
import math
from collections.abc import Callable
from fractions import Fraction
from section_6_06 import deferred_level

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_6_10 import (
    analytic_pv, enumerated_pv, future_value, perpetuity, tail, relative_horizon)

def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-11, abs_tol=1e-9), (a, b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError(f"expected {exc.__name__}")

def run() -> None:
    cases = 0
    for c in (-100, 0, 100, 1000):
        for g, r in ((0, 0), (0, 0.05), (0.03, 0.05),
                     (0.08, 0.03), (0.04, 0.04), (-0.02, -0.01)):
            for n in (0, 1, 3, 10):
                for due in (False, True):
                    pv = analytic_pv(c, g, r, n, due)
                    close(pv, enumerated_pv(c, g, r, n, due))
                    close(future_value(c, g, r, n, due), pv*(1+r)**n)
                    cases += 1
    close(analytic_pv(100, 0, 0.05, 3), 100/1.05+100/1.05**2+100/1.05**3)
    close(future_value(100, 0, 0.05, 3), 315.25)
    close(future_value(100, 0, 0.05, 3, True), 331.0125)
    close(analytic_pv(250, 0, 0, 8), 2000)
    close(analytic_pv(100, 0.04, 0.04, 5), 500/1.04)
    close(perpetuity(150, 0, 0.06), 2500)
    close(perpetuity(150, 0.02, 0.06), 3750)
    for n in (0, 1, 5, 10, 30):
        close(analytic_pv(1000, 0.03, 0.05, n) +
              tail(1000, 0.03, 0.05, n), perpetuity(1000, 0.03, 0.05))
    assert relative_horizon(0.8, 0.01) == 21
    rejects(ValueError, perpetuity, 100, 0.05, 0.05)
    rejects(ValueError, perpetuity, 100, 0.08, 0.03)
    rejects(ValueError, analytic_pv, 100, 0, -1, 3)
    rejects(ValueError, analytic_pv, 100, -1, 0, 3)
    rejects(ValueError, analytic_pv, 100, 0, 0, -1)
    rejects(TypeError, analytic_pv, 100, 0, 0, True)
    rejects(TypeError, analytic_pv, True, 0, 0, 3)
    rejects(ValueError, analytic_pv, float("nan"), 0, 0, 3)
    rejects(ValueError, relative_horizon, 1, 0.01)
    assert cases == 192
    for function in (analytic_pv, enumerated_pv, future_value):
        rejects(TypeError, function, 100, 0, 0.05, 1, "False")
    assert future_value(100, 0, -0.5, 1100) == 200
    assert tail(0, 2, 0, 1000) == enumerated_pv(0, 2, 0, 1000) == 0
    rejects(OverflowError, perpetuity, 1e308, 0, 0.01)
    for k in range(1, 101):
        threshold = 0.5**k
        assert relative_horizon(0.5, threshold) == k
        assert relative_horizon(-0.5, math.nextafter(threshold, 0)) == k+1
        assert relative_horizon(0.5, math.nextafter(threshold, 1)) == k
    assert Fraction(4, 5)**21 <= Fraction(1, 100) < Fraction(4, 5)**20
    close(deferred_level(150, 0.06, 3), 2099.0482075807545)
    close(tail(150, 0.02, 0.06, 5), 3093.875263858953)
    # Exact decimal rates from the printed exercises, independent of float inputs.
    for first, growth, rate, count in ((100, 0, 5, 3), (80, 0, 0, 12),
                                      (100, 3, 5, 3), (100, 4, 4, 5),
                                      (100, 8, 3, 4), (150, 2, 6, 5),
                                      (1000, 3, 5, 10)):
        d = Fraction(100 + rate, 100)
        for due in (False, True):
            cash = Fraction(first)
            balance = Fraction(0)
            for _ in range(count):
                balance = (balance + cash)*d if due else balance*d + cash
                cash *= Fraction(100 + growth, 100)
            args = (first, growth/100, rate/100, count, due)
            close(future_value(*args), float(balance))
            close(analytic_pv(*args), float(balance/d**count))
            close(enumerated_pv(*args), float(balance/d**count))
    print("PASS: 300 horizon boundaries and 42 exact-balance comparisons")
    print(f"PASS: {cases} Chapter 6 valuation scenarios plus boundary checks")

if __name__ == "__main__":
    run()
