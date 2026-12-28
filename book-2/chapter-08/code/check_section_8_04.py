"""Reference checks for Section 8.4."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_8_04 import (
    finite, chain_derivative, nested_power_derivative, variable_rate_pv,
    variable_rate_pv_derivative, discrete_future_value,
    discrete_future_value_derivative, price, log_price_growth,
    centered_difference)

def close(a: float, b: float, rel_tol: float = 1e-7, abs_tol: float = 1e-8) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], function: Callable[..., object], *args: object) -> None:
    try:
        function(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def run() -> None:
    for x in (-3, -1, 0, 1, 2, 5):
        close(nested_power_derivative(x), 24*x*(3*x*x+2)**3)
        close(chain_derivative(lambda u:4*u**3, lambda z:3*z*z+2,
                               lambda z:6*z, x), nested_power_derivative(x))
        close(centered_difference(lambda z:(3*z*z+2)**4, x, 1e-5),
              nested_power_derivative(x), rel_tol=1e-6)
    close(variable_rate_pv_derivative(1000, 4, 1), -8*math.exp(-0.128))
    for z in (-5, 0, 1, 5):
        for years in (0, 1, 4):
            def pv(v: float) -> float:
                return variable_rate_pv(1000, years, v)
            close(centered_difference(pv, z), variable_rate_pv_derivative(1000, years, z))
            def fv(v: float) -> float:
                return discrete_future_value(2000, 12, years, v)
            close(centered_difference(fv, z), discrete_future_value_derivative(2000, 12, years, z))
    for t in (0, 1, 3, 10):
        close(centered_difference(lambda x:math.log(price(x)), t),
              log_price_growth(t))
    rejects(ValueError, variable_rate_pv, -1, 4, 0)
    rejects(ValueError, variable_rate_pv, 1000, -1, 0)
    rejects(ValueError, discrete_future_value, 1000, 0, 2, 0)
    rejects(ValueError, discrete_future_value, 1000, 12, -1, 0)
    rejects(ValueError, discrete_future_value, 1000, 12, 2, -20000)
    rejects(ValueError, price, -50)
    rejects(ValueError, centered_difference, lambda x:x*x, 2, 0)
    rejects(TypeError, chain_derivative, None, lambda x:x, lambda x:1, 0)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    # Differentiate the expanded polynomial independently.
    for index in range(-256, 257):
        point = Fraction(index, 16)
        expected = 648*point**7 + 1296*point**5 + 864*point**3 + 192*point
        assert nested_power_derivative(float(point)) == float(expected)
    assert chain_derivative(math.exp, lambda x: 1, lambda x: 0, 3) == 0
    for index in range(-32, 33):
        point_f = index/8
        close(chain_derivative(math.exp, lambda x: -3*x*x, lambda x: -6*x, point_f),
              -6*point_f*math.exp(-3*point_f**2), 2e-15, 0)
        close(chain_derivative(lambda u: 1/u, lambda x: 1+x*x, lambda x: 2*x, point_f),
              2*point_f/(1+point_f**2), 2e-15, 0)
    # Price and FV use the documented rounded bases. Check the derivatives
    # through V'/V, using direct powers for the independent FV reference.
    checks = 0
    with localcontext(Context(prec=120)):
        for z in (-10, 0, 1, 10):
            for horizon in (0, 0.25, 2, 4):
                time = Decimal(horizon)
                rate = Decimal(0.03 + 0.002*z)
                price_ref = 1000/(rate*time).exp()
                close(variable_rate_pv(1000, horizon, z), float(price_ref), 2e-15, 0)
                close(variable_rate_pv_derivative(1000, horizon, z),
                      float(-time*Decimal(0.002)*price_ref), 2e-15, 0)
                checks += 2
                for n in (1, 12, 365):
                    base = Decimal(1 + (0.04 + 0.001*z)/n)
                    future = 2000*base**(n*time)
                    close(discrete_future_value(2000, n, horizon, z), float(future), 2e-15, 0)
                    close(discrete_future_value_derivative(2000, n, horizon, z),
                          float(future*time*Decimal(0.001)/base), 2e-15, 0)
                    checks += 2
    assert checks == 128
    print("PASS: 513 polynomial, 130 composite and 128 financial comparisons")
    print("PASS: Section 8.4 reference checks")

if __name__ == "__main__":
    run()
