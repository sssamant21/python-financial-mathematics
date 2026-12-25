"""Reference checks for Section 7.10."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from section_7_06 import discount_relative_change
from section_7_07 import project_profit

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_7_10 import (
    finite, discrete_future_value, continuous_future_value,
    continuous_present_value, effective_from_continuous,
    continuous_from_effective, log_return, annuity_factor,
    bond_residual, bisection)

def close(a: float, b: float, rel_tol: float = 1e-10, abs_tol: float = 1e-9) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], function: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        function(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def run() -> None:
    close(discrete_future_value(2500, 0.06, 1, 3), 2500*(1.06)**3)
    close(continuous_future_value(2500, 0.06, 3), 2500*math.exp(0.18))
    close(continuous_present_value(10000, 0.03, 4), 10000*math.exp(-0.12))
    close(effective_from_continuous(0.05), math.exp(0.05)-1)
    close(continuous_from_effective(0.08), math.log(1.08))
    close(log_return(100, 103), math.log(1.03))
    close(continuous_future_value(1, -0.01, 2), math.exp(-0.02))
    close(math.expm1(-0.007), math.exp(-0.007)-1)
    for n in (0, 1, 5, 10):
        for r in (-0.1, 0, 1e-10, 0.05):
            close(annuity_factor(r, n), math.fsum((1+r)**k for k in range(n)))
    close(annuity_factor(0, 10), 10)
    close(bond_residual(0.06), 0)
    assert bond_residual(0) > 0 and bond_residual(0.2) < 0
    root, bracket, iterations = bisection(bond_residual, 0, 0.2)
    close(root, 0.06)
    assert bracket[0] <= 0.06 <= bracket[1]
    assert iterations > 0 and bracket[1]-bracket[0] <= 2e-10
    rejects(ValueError, discrete_future_value, 100, 0.05, 0, 1)
    rejects(ValueError, discrete_future_value, 100, -2, 1, 1)
    rejects(ValueError, continuous_present_value, 100, 0.05, -1)
    rejects(ValueError, continuous_from_effective, -1)
    rejects(ValueError, log_return, 0, 100)
    rejects(ValueError, annuity_factor, -1, 10)
    rejects(ValueError, bisection, bond_residual, 0.2, 0.3)
    rejects(RuntimeError, bisection, lambda x: x*x-2, 1, 2,
            tolerance=1e-20, max_iterations=1)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    assert bracket[0] <= Fraction(3, 50) <= bracket[1]
    assert abs(Fraction(root)-Fraction(3, 50)) <= 1e-10
    assert bond_residual(bracket[0]) >= 0 >= bond_residual(bracket[1])
    assert bond_residual(1e200) == -1000
    assert Fraction(1, 2**17) <= Fraction(1, 100000) < Fraction(1, 2**16)
    def profit(q: float) -> float:
        return project_profit(q, 24, 15, 1800)

    assert profit(100) == -900 and profit(300) == 900
    assert bisection(profit, 100, 300)[0] == 200
    close(discount_relative_change(0.001, 7), -0.006975557066764895)
    rejects(OverflowError, effective_from_continuous, -40)
    rejects(OverflowError, continuous_future_value, 1e308, 1, 1)
    assert discrete_future_value(1e-300, 1, 1, 1100) == math.ldexp(1e-300, 1100)
    assert annuity_factor(1e200, 2) == 1e200
    with localcontext(Context(prec=120)):
        for cash, force in ((1e300, 800), (-1e-300, -800)):
            close(continuous_present_value(cash, force, 1),
                  float(Decimal(cash)*Decimal(-force).exp()), 2e-15, 0)
        prices = (1e-300, 1e-100, 1, 100, 103, 1e200, 1e300)
        checks = 0
        for start in prices:
            for end in (*prices, math.nextafter(start, 0), math.nextafter(start, math.inf)):
                expected = (Decimal(end)/Decimal(start)).ln()
                close(log_return(start, end), float(expected), 2e-15, 0)
                checks += 1
        assert checks == 63
        checks = 0
        for principal in (-100, 0, 2500):
            for rate in (-0.5, -1e-16, 0, 1e-16, 0.06, 0.2):
                for years in (0, 0.5, 1, 3, 10):
                    dec_rate, t = Decimal(rate), Decimal(years)
                    factor = (dec_rate*t).exp()
                    close(continuous_future_value(principal, rate, years), float(principal*factor), 2e-15, 0)
                    close(continuous_present_value(principal, rate, years), float(principal/factor), 2e-15, 0)
                    checks += 2
                    for m in (1, 2, 12, 365):
                        value = principal*(1+dec_rate/m)**(m*t)
                        close(discrete_future_value(principal, rate, m, years), float(value), 2e-15, 0)
                        checks += 1
    assert checks == 540
    print("PASS: 540 valuation comparisons and 63 log returns")
    print("PASS: Section 7.10 chapter review reference checks")

if __name__ == "__main__":
    run()
