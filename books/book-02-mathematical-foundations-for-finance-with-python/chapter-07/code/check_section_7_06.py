"""Reference checks for Section 7.6."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_7_06 import (
    finite, log_quotient, exp_quotient, power_quotient, sin_quotient, cos_quotient,
    log_return, discount_relative_change, discount_linear_approximation,
    annuity_factor)

def close(a: float, b: float, rel_tol: float = 1e-11, abs_tol: float = 1e-10) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def run() -> None:
    close(log_quotient(0), 1)
    close(exp_quotient(0), 1)
    close(power_quotient(0, 7), 7)
    close(sin_quotient(0), 1)
    for h in (-0.1, -0.01, -1e-8, 1e-8, 0.01, 0.1):
        close(log_quotient(h), math.log1p(h)/h)
        close(exp_quotient(h), math.expm1(h)/h)
        close(sin_quotient(h), math.sin(h)/h)
        for a in (-2, 0, 0.5, 1, 7):
            close(power_quotient(h, a), math.expm1(a*math.log1p(h))/h)
    for a in (-2, 0, 0.5, 1, 7):
        close(power_quotient(0, a), a)
    for h in (1e-8, 1e-10, 1e-12):
        close(log_quotient(h), 1, rel_tol=1e-7)
        close(exp_quotient(h), 1, rel_tol=1e-7)
        close(power_quotient(h, 7), 7, rel_tol=1e-7)
    close(log_return(-0.02), math.log(0.98))
    close(discount_relative_change(0.001, 5), math.exp(-0.005)-1)
    close(discount_linear_approximation(0.001, 5), -0.005)
    for t in (0, 1, 5, 10):
        for h in (-0.01, 0, 0.01):
            close(discount_relative_change(h, t), math.expm1(-h*t))
    close(annuity_factor(0, 12), 12)
    for n in (0, 1, 5, 12):
        for r in (-0.1, 0, 1e-10, 0.05):
            close(annuity_factor(r, n), math.fsum((1+r)**k for k in range(n)))
    rejects(ValueError, log_quotient, -1)
    rejects(ValueError, power_quotient, -1, 2)
    rejects(ValueError, log_return, -1)
    rejects(ValueError, annuity_factor, -1, 5)
    rejects(TypeError, annuity_factor, 0, True)
    rejects(ValueError, discount_relative_change, 0.01, -1)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    assert cos_quotient(0) == 0
    assert annuity_factor(1e200, 2) == power_quotient(1e200, 2) == 1e200
    assert power_quotient(1e200, -1e308) == -1e-200
    assert power_quotient(math.ulp(0.0), 0.5) == 0.5
    rejects(OverflowError, exp_quotient, 1000)
    rejects(OverflowError, discount_linear_approximation, 1e308, 2)
    rejects(OverflowError, discount_relative_change, math.ulp(0.0), 0.25)
    with localcontext(Context(prec=140)):
        close(exp_quotient(710), float((Decimal(710).exp()-1)/710), 2e-15, 0)
        checks = 0
        for sign in (-1, 1):
            for k in range(1, 41):
                h = sign*10.0**(-k)
                x = Decimal(h)
                # Taylor polynomials through degree 19 for |h| <= 0.1.
                sine = sum((-1)**i*x**(2*i)/math.factorial(2*i+1) for i in range(10))
                cosine = sum((-1)**(i+1)*x**(2*i-1)/math.factorial(2*i) for i in range(1, 11))
                close(sin_quotient(h), float(sine), 2e-15, 0)
                close(cos_quotient(h), float(cosine), 2e-15, 0)
                close(log_quotient(h), float((1+x).ln()/x), 2e-15, 0)
                close(exp_quotient(h), float((x.exp()-1)/x), 2e-15, 0)
                checks += 4
                for a in (-2, -0.5, 0.5, 1, 7, 12):
                    expected = ((1+x)**Decimal(a)-1)/x
                    close(power_quotient(h, a), float(expected), 2e-15, 0)
                    checks += 1
                for t in (1, 5, 10):
                    change = (-x*t).exp()-1
                    close(discount_relative_change(h, t), float(change), 2e-15, 0)
                    assert change >= -x*t
    assert checks == 800
    print("PASS: 800 quotient checks and 240 discount changes")
    print("PASS: Section 7.6 reference checks")

if __name__ == "__main__":
    run()
