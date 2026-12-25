"""Reference checks for Section 8.5."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_8_05 import (
    finite, exponential_derivative, logarithm_derivative,
    accumulation, accumulation_time_derivative, accumulation_rate_derivative,
    present_value, present_value_rate_derivative, present_value_rate_shock,
    log_return, power_elasticity, stable_exponential_difference_quotient,
    centered_difference)

def close(a: float, b: float, rel_tol: float = 1e-8, abs_tol: float = 1e-8) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def run() -> None:
    for x in (-2.0, -1, 0, 1, 3):
        close(exponential_derivative(x, 7, 3), 21*math.exp(3*x))
        close(centered_difference(lambda z:7*math.exp(3*z), x, 1e-5),
              exponential_derivative(x, 7, 3), rel_tol=1e-6)
    for x in (0, 0.5, 1, 5):
        close(logarithm_derivative(x), 2/(1+2*x))
        close(centered_difference(lambda z:math.log1p(2*z), x, 1e-5),
              logarithm_derivative(x), rel_tol=1e-6)
    for r in (-0.02, 0, 0.03, 0.08):
        for t in (0, 1, 4, 10):
            a = accumulation(1000, r, t)
            close(accumulation_time_derivative(1000, r, t), r*a)
            close(accumulation_rate_derivative(1000, r, t), t*a)
            pv = present_value(5000, r, t)
            close(present_value_rate_derivative(5000, r, t), -t*pv)
            h = 1e-4
            close(present_value_rate_shock(5000, r, t, h),
                  present_value(5000, r+h, t)-pv, rel_tol=1e-6, abs_tol=1e-8)
    close(accumulation(1000, 0.04, 5), 1000*math.exp(0.2))
    close(log_return(100, 103), math.log(1.03))
    close(power_elasticity(1.5), 1.5)
    for h in (1e-2, 1e-6, 1e-10):
        close(stable_exponential_difference_quotient(0.3, h),
              math.exp(0.3)*math.expm1(h)/h)
    rejects(ValueError, logarithm_derivative, -0.5)
    rejects(ValueError, accumulation, -1, 0.05, 3)
    rejects(ValueError, present_value, 100, 0.05, -1)
    rejects(ValueError, log_return, 0, 100)
    rejects(ValueError, stable_exponential_difference_quotient, 1, 0)
    rejects(ValueError, centered_difference, lambda x:x*x, 1, 0)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    # Use unrounded values for the printed sensitivities.
    assert format(accumulation_rate_derivative(1000, .04, 5), ".6f") == "6107.013791"
    slope = present_value_rate_derivative(5000, .03, 4)
    assert format(slope, ".6f") == "-17738.408734"
    assert format(slope * .0001, ".6f") == "-1.773841"
    assert format(present_value_rate_shock(5000, .03, 4, .0001), ".6f") == "-1.773486"
    with localcontext(Context(prec=100)):
        for rate in (-.08, -.01, 0., .03, .04):
            for years in (0, 1, 4, 5, 30):
                dr, dt = Decimal(rate), Decimal(years)
                factor = (dr * dt).exp()
                amount = 1000 * factor
                price = 5000 / factor
                for actual, expected in (
                    (accumulation(1000, rate, years), amount),
                    (accumulation_time_derivative(1000, rate, years), dr * amount),
                    (accumulation_rate_derivative(1000, rate, years), dt * amount),
                    (present_value(5000, rate, years), price),
                    (present_value_rate_derivative(5000, rate, years), -dt * price),
                ):
                    close(actual, float(expected), 2e-15, 0)
                for shock in (-.0001, -1e-20, 1e-20, .0001):
                    shifted = 5000 / ((dr + Decimal(shock)) * dt).exp()
                    close(present_value_rate_shock(5000, rate, years, shock),
                          float(shifted - price), 2e-15, 0)
        for start in (1e-300, 1., 100., 1e300):
            for end in (math.nextafter(start, 0.), start, math.nextafter(start, math.inf),
                        1e-300, 103., 1e300):
                close(log_return(start, end), float(Decimal(end).ln() - Decimal(start).ln()), 2e-15, 0)
    for step in (-.5, .5):
        rejects(ValueError, centered_difference, math.log, .5, step)
    print("PASS: Section 8.5 reference checks")

if __name__ == "__main__":
    run()
