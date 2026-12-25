"""Reference checks for Section 8.1."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_8_01 import (
    finite, quadratic, quadratic_derivative, forward_difference,
    centered_difference, present_value, present_value_derivative,
    stable_present_value_difference_quotient, profit, marginal_profit)

def close(a: float, b: float, rel_tol: float = 1e-9, abs_tol: float = 1e-9) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def run() -> None:
    for x in (-3, 0, 2, 10):
        close(quadratic_derivative(x), 2*x)
        close(centered_difference(quadratic, x, 1e-4), 2*x)
        close(forward_difference(quadratic, x, 1e-4), 2*x+1e-4)
    for c in (0, 100, 1000):
        for r in (-0.01, 0, 0.05):
            for t in (0, 1, 3, 10):
                pv = present_value(c, r, t)
                close(pv, c*math.exp(-r*t))
                close(present_value_derivative(c, r, t), -t*pv)
                for h in (-1e-6, 1e-6):
                    q = stable_present_value_difference_quotient(c, r, t, h)
                    close(q, -t*pv, rel_tol=1e-5)
    close(marginal_profit(100), 8)
    close(profit(101)-profit(100), 7.98)
    rejects(ValueError, forward_difference, quadratic, 1, 0)
    rejects(ValueError, centered_difference, quadratic, 1, 0)
    rejects(ValueError, stable_present_value_difference_quotient, 100, 0.05, 3, 0)
    rejects(ValueError, present_value, -1, 0.05, 3)
    rejects(ValueError, present_value, 100, 0.05, -1)
    rejects(ValueError, marginal_profit, -1)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    rejects(ValueError, profit, 1e308)
    rejects(ValueError, quadratic, 1e200)
    rejects(ValueError, quadratic_derivative, 1e308)
    rejects(ValueError, centered_difference, quadratic, 1, 1e-30)
    rejects(ValueError, forward_difference, lambda x: math.nan, 1, 1)
    assert centered_difference(lambda x: x, 0, 1e308) == 1
    assert centered_difference(abs, 0, 0.01) == 0
    assert forward_difference(abs, 0, -0.01) == -1
    assert forward_difference(abs, 0, 0.01) == 1
    for i in range(-20, 21):
        for k in range(1, 11):
            for sign in (-1, 1):
                step = sign*2.0**(-k)
                assert forward_difference(quadratic, i, step) == 2*i + step
                assert centered_difference(quadratic, i, step) == 2*i
    for units in range(501):
        assert profit(units) == float(Fraction(600*units-units**2-25000, 50))
        assert marginal_profit(units) == float(Fraction(300-units, 25))
        close(profit(units+1)-profit(units), marginal_profit(units)-0.02)
    with localcontext(Context(prec=120)):
        checks = 0
        for cash, rate, years in ((500, 0.04, 2), (1000, 0.05, 3), (100, -0.03, 7)):
            base = Decimal(cash)*(-Decimal(rate)*years).exp()
            close(present_value(cash, rate, years), float(base), 2e-15, 0)
            close(present_value_derivative(cash, rate, years), float(-years*base), 2e-15, 0)
            checks += 2
            for shock in (-0.001, -0.0001, -1e-30, 1e-30, 0.0001, 0.001):
                shifted = Decimal(cash)*(-(Decimal(rate)+Decimal(shock))*years).exp()
                expected = (shifted-base)/Decimal(shock)
                actual = stable_present_value_difference_quotient(cash, rate, years, shock)
                close(actual, float(expected), 2e-15, 0)
                checks += 1
    assert checks == 24
    print("PASS: 1640 quadratic differences, 501 profit scenarios, 24 high-precision PV checks")
    print("PASS: Section 8.1 reference checks")

if __name__ == "__main__":
    run()
