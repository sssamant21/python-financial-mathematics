"""Reference checks for Section 8.2."""
import math
from collections.abc import Callable
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_8_02 import (
    finite, coefficients, polynomial, derivative_coefficients,
    polynomial_derivative, centered_difference, revenue, marginal_revenue,
    cost, marginal_cost, profit, marginal_profit)

def close(a: float, b: float, rel_tol: float = 1e-9, abs_tol: float = 1e-8) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def run() -> None:
    assert derivative_coefficients((12,)) == (0.0,)
    assert derivative_coefficients((12, -9, 5, -3, 7)) == (-9.0, 10.0, -9.0, 28.0)
    close(polynomial_derivative((12, -9, 5, -3, 7), 2), 199)
    for x in (-2, 0, 1, 2, 4):
        close(polynomial_derivative((9, -6, 0, 4), x), 12*x*x-6)
        close(polynomial_derivative((7,), x), 0)
        close(polynomial_derivative((0, 0, 1), x), 2*x)
        close(centered_difference(lambda z: polynomial((9, -6, 0, 4), z), x, 1e-4),
              polynomial_derivative((9, -6, 0, 4), x), rel_tol=1e-6)
    for q in (0, 50, 100, 150, 300):
        close(revenue(q), 100*q-0.2*q*q)
        close(cost(q), 1000+20*q+0.05*q*q)
        close(profit(q), revenue(q)-cost(q))
        close(marginal_profit(q), marginal_revenue(q)-marginal_cost(q))
        close(marginal_profit(q), 80-0.5*q)
    close(marginal_revenue(100), 60)
    close(marginal_cost(100), 30)
    close(marginal_profit(100), 30)
    close(profit(101)-profit(100), 29.75)
    rejects(ValueError, coefficients, ())
    rejects(TypeError, coefficients, None)
    rejects(ValueError, centered_difference, lambda x: x*x, 1, 0)
    rejects(ValueError, revenue, -1)
    rejects(ValueError, revenue, 501)
    rejects(ValueError, cost, -1)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    # Independent sums of powers check the Horner paths.
    comparisons = 0
    for degree in range(13):
        coeffs = tuple((-1)**i*(2*i+1)/8 for i in range(degree+1))
        for index in range(-20, 21):
            point = Fraction(index, 8)
            exact = sum(Fraction(c)*point**i for i, c in enumerate(coeffs))
            slope = sum(i*Fraction(c)*point**(i-1) for i, c in enumerate(coeffs) if i)
            assert polynomial(coeffs, float(point)) == float(exact)
            assert polynomial_derivative(coeffs, float(point)) == float(slope)
            comparisons += 2
    assert comparisons == 1066
    rejects(OverflowError, derivative_coefficients, (0, 0, 1e308))
    assert polynomial_derivative((0, 0, 1e308), 0.5) == 1e308
    rejects(OverflowError, cost, 1e308)
    rejects(ValueError, centered_difference, revenue, 500, 0.01)
    for amount in range(501):
        assert revenue(amount) == float(100*amount-Fraction(amount**2, 5))
        assert marginal_revenue(amount) == float(100-Fraction(2*amount, 5))
        close(profit(amount), -1000+80*amount-amount**2/4)
        close(marginal_profit(amount), 80-amount/2)
        if amount < 500:
            close(profit(amount+1)-profit(amount), 79.75-amount/2)
    for cutoff in (250, 500):
        below = math.nextafter(cutoff, 0)
        assert revenue(below) == float(100*Fraction(below)-Fraction(below)**2/5)
        assert marginal_revenue(below) == float(100-2*Fraction(below)/5)
    assert revenue(math.nextafter(500, 0)) > 0 == revenue(500)
    assert marginal_revenue(math.nextafter(250, 0)) > 0 == marginal_revenue(250)
    assert marginal_revenue(math.nextafter(250, math.inf)) < 0
    rejects(ValueError, revenue, math.nextafter(500, math.inf))
    print("PASS: 1066 polynomial comparisons, 501 sales quantities and 500 unit changes")
    print("PASS: Section 8.2 reference checks")

if __name__ == "__main__":
    run()
