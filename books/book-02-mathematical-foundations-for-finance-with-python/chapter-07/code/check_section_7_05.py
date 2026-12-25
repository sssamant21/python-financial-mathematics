"""Reference checks for Section 7.5."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_7_05 import (
    finite, periodic_factor, continuous_factor,
    effective_from_continuous, continuous_from_effective,
    continuous_discount, present_value, relative_error)

def close(a: float, b: float, rel_tol: float = 1e-11, abs_tol: float = 1e-10) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def run() -> None:
    close(periodic_factor(0.06, 1, 2), 1.06**2)
    close(continuous_factor(0.06, 2), math.exp(0.12))
    close(effective_from_continuous(0.06), math.exp(0.06)-1)
    close(continuous_from_effective(0.05), math.log(1.05))
    close(present_value(500, 0.03, 2), 500*math.exp(-0.06))
    for delta in (-0.3, -0.01, 0, 1e-12, 0.03, 0.2):
        close(continuous_from_effective(effective_from_continuous(delta)), delta)
        for t in (0, 0.5, 1, 2, 10):
            close(continuous_factor(delta, t)*continuous_discount(delta, t), 1)
    for j in (-0.2, 0, 0.06, 0.2):
        for t in (0, 0.5, 2, 5):
            errors = [relative_error(j, m, t) for m in (1, 10, 100, 10000)]
            assert errors[-1] <= errors[0] + 1e-12
            close(periodic_factor(j, 10000, t), continuous_factor(j, t), rel_tol=1e-4)
    close(periodic_factor(0, 12, 3), 1)
    close(continuous_factor(0, 3), 1)
    rejects(ValueError, periodic_factor, -2, 1, 1)
    rejects(ValueError, periodic_factor, 0.05, 0, 1)
    rejects(TypeError, periodic_factor, 0.05, True, 1)
    rejects(ValueError, periodic_factor, 0.05, 12, -1)
    rejects(ValueError, continuous_factor, 0.05, -1)
    rejects(ValueError, continuous_discount, 0.05, -1)
    rejects(ValueError, continuous_from_effective, -1)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    rejects(OverflowError, continuous_factor, -800, 1)
    rejects(OverflowError, continuous_discount, 800, 1)
    rejects(OverflowError, effective_from_continuous, -40)
    rejects(OverflowError, periodic_factor, -0.9, 1, 1000)
    rejects(OverflowError, relative_error, 1e-200, 1, 1)
    assert relative_error(-0.9, 1, 1000) == 1
    assert present_value(0, -800, 1) == 0
    close(relative_error(0.06, 10**16, 2), 3.6e-19, 1e-14, 0)
    with localcontext(Context(prec=140)):
        for cash, force in ((1e300, 800), (-1e-300, -800)):
            expected_pv = float(Decimal(cash)*Decimal(-force).exp())
            close(present_value(cash, force, 1), expected_pv, 1e-14, 0)
        cases = 0
        for rate in (-0.99, -0.2, -0.01, -1e-16, 0, 1e-16, 0.01, 0.06, 0.2, 1):
            for frequency in (1, 2, 4, 12, 365, 10000, 10**16):
                for years in (0, 0.5, 1, 2, 5, 10):
                    # Independent direct powers, including fractional exponents.
                    base = 1 + Decimal(rate)/frequency
                    discrete = base**(frequency*Decimal(years))
                    continuous = (Decimal(rate)*Decimal(years)).exp()
                    error = abs(discrete-continuous)/continuous
                    close(periodic_factor(rate, frequency, years), float(discrete), 2e-15, 0)
                    close(relative_error(rate, frequency, years), float(error), 2e-15, 0)
                    cases += 1
    assert cases == 420
    print("PASS: 420 periodic factors and 420 relative errors against direct powers")
    print("PASS: Section 7.5 reference checks")

if __name__ == "__main__":
    run()
