"""Reference checks for Section 7.8."""
import math
from collections.abc import Callable
from fractions import Fraction
from section_7_07 import bisection, bond_yield_residual

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_7_08 import (
    finite, removable_expression, removable_stable,
    oscillation_sequences, exponential_quotient,
    present_value_direct, present_value_log)

def close(a: float, b: float, rel_tol: float = 1e-10, abs_tol: float = 1e-9) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def run() -> None:
    for x in (-5, 0, 0.5, 1.5, 2, 10):
        close(removable_expression(x), x+1)
        close(removable_stable(x), x+1)
    rejects(ValueError, removable_expression, 1)
    rejects(ValueError, removable_stable, 1)
    for n in (1, 2, 10, 100):
        x, y = oscillation_sequences(n)
        assert x > 0 and y > 0
        close(math.sin(1/x), 0, abs_tol=1e-11)
        close(math.sin(1/y), 1, abs_tol=1e-11)
    rejects(ValueError, oscillation_sequences, 0)
    rejects(ValueError, oscillation_sequences, True)
    close(exponential_quotient(0), 1)
    for h in (-0.1, -1e-8, 1e-8, 0.1):
        close(exponential_quotient(h), math.expm1(h)/h)
    for c in (-100, 0, 100, 1000):
        for r in (-0.1, 0, 1e-8, 0.05):
            for n in (0, 1, 5, 10):
                close(present_value_direct(c, r, n),
                      present_value_log(c, r, n))
    rejects(ValueError, present_value_direct, 100, -1, 2)
    rejects(ValueError, present_value_log, 100, -1, 2)
    rejects(TypeError, present_value_direct, 100, 0.05, True)
    rejects(ValueError, present_value_log, 100, 0.05, -1)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    rejects(ArithmeticError, oscillation_sequences, 10**17)
    rejects(OverflowError, removable_expression, 1e200)
    assert removable_stable(1e200) == 1e200
    assert exponential_quotient(1e-16) == 1
    assert math.isfinite(exponential_quotient(710))
    comparisons = 0
    for fn in (present_value_direct, present_value_log):
        for amount in (-1000, 0, 1, 100, 1e100):
            for rate in (-0.75, -0.1, -1e-16, 0, 1e-16, 0.05, 0.25, 1):
                for periods in (0, 1, 2, 5, 10, 30, 100):
                    expected = Fraction(amount)/(1+Fraction(rate))**periods
                    close(fn(amount, rate, periods), float(expected), 2e-15, 0)
                    comparisons += 1
        close(fn(1000, 1e-16, 10**16), 1000/math.e, 2e-15, 0)
        assert fn(1e300, 1, 1100) == math.ldexp(1e300, -1100)
        assert fn(1e-300, -0.5, 1100) == math.ldexp(1e-300, 1100)
        assert fn(0, -0.5, 10000) == 0
        rejects(OverflowError, fn, 1, 1, 1100)
        rejects(OverflowError, fn, 1, -0.5, 1100)
    assert comparisons == 560
    def residual(y: float) -> float:
        return bond_yield_residual(y, (50, 1050), 1000)

    estimate, (lo, hi), _ = bisection(residual, 0, 0.1)
    assert lo <= Fraction(1, 20) <= hi
    assert abs(Fraction(estimate)-Fraction(1, 20)) <= 1e-10
    assert residual(lo) >= 0 >= residual(hi)
    print(f"PASS: {comparisons} exact-rational PV comparisons and yield bracket")
    print("PASS: Section 7.8 reference checks")

if __name__ == "__main__":
    run()
