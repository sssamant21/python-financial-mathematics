"""Section 8.5: exponential and logarithmic derivatives in finance."""
import math
from collections.abc import Callable
from fractions import Fraction
from section_8_01 import _scaled_pv, centered_difference as _centered_difference

def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} is outside finite float range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x

def exponential_derivative(x: float, scale: float = 1.0, growth: float = 1.0) -> float:
    x, a, k = finite(x, "x"), finite(scale, "scale"), finite(growth, "growth")
    if a == 0 or k == 0:
        return a*k
    return _scaled_pv(Fraction(a)*Fraction(k), Fraction(k)*Fraction(x))

def logarithm_derivative(x: float, offset: float = 1.0, slope: float = 2.0) -> float:
    x, a, b = finite(x, "x"), finite(offset, "offset"), finite(slope, "slope")
    u = a+b*x
    if u <= 0:
        raise ValueError("logarithm argument must be positive")
    # Preserve the existing rounded-argument domain gate above.
    argument = Fraction(a)+Fraction(b)*Fraction(x)
    if b == 0:
        return b
    try:
        result = float(Fraction(b)/argument)
    except OverflowError as exc:
        raise ValueError("logarithm derivative outside finite float range") from exc
    return finite(result, "logarithm derivative")

def _accumulation_inputs(principal: float, rate: float, years: float) -> tuple[float, float, float]:
    p, r, t = finite(principal, "principal"), finite(rate, "rate"), finite(years, "years")
    if p < 0 or t < 0:
        raise ValueError("principal and years must be nonnegative")
    return p, r, t

def accumulation(principal: float, rate: float, years: float) -> float:
    p, r, t = _accumulation_inputs(principal, rate, years)
    if p == 0:
        return p
    return _scaled_pv(Fraction(p), Fraction(r)*Fraction(t))

def accumulation_time_derivative(principal: float, rate: float, years: float) -> float:
    # Retain rate-first validation, then the value helper's input order.
    r = finite(rate, "rate")
    p, r, t = _accumulation_inputs(principal, rate, years)
    if p == 0 or r == 0:
        return p*r
    return _scaled_pv(Fraction(p)*Fraction(r), Fraction(r)*Fraction(t))

def accumulation_rate_derivative(principal: float, rate: float, years: float) -> float:
    # A finite sensitivity need not require a representable accumulated value.
    t = finite(years, "years")
    p, r, t = _accumulation_inputs(principal, rate, years)
    if p == 0 or t == 0:
        return p*t
    return _scaled_pv(Fraction(p)*Fraction(t), Fraction(r)*Fraction(t))

def _present_value_inputs(payment: float, rate: float, years: float) -> tuple[float, float, float]:
    c, r, t = finite(payment, "payment"), finite(rate, "rate"), finite(years, "years")
    if c < 0 or t < 0:
        raise ValueError("payment and years must be nonnegative")
    return c, r, t

def present_value(payment: float, rate: float, years: float) -> float:
    c, r, t = _present_value_inputs(payment, rate, years)
    if c == 0 or t == 0:
        return c
    return _scaled_pv(Fraction(c), -Fraction(r)*Fraction(t))

def present_value_rate_derivative(payment: float, rate: float, years: float) -> float:
    # Preserve years-first validation, independently of any rounded price.
    t = finite(years, "years")
    c, r, t = _present_value_inputs(payment, rate, years)
    if c == 0 or t == 0:
        return -t*c
    return _scaled_pv(-Fraction(t)*Fraction(c), -Fraction(r)*Fraction(t))

def present_value_rate_shock(payment: float, rate: float, years: float, change: float) -> float:
    t, h = finite(years, "years"), finite(change, "change")
    c, r, t = _present_value_inputs(payment, rate, years)
    if c == 0 or t == 0 or h == 0:
        # Algebraic zero with the sign of -c*t*h; no large product is formed.
        return -0. * c * t * h
    amount, base, term, shift = map(Fraction, (c, r, t, h))
    gap = abs(term*shift)
    # Factor out the larger complete price before taking the difference.
    if shift > 0:
        return _scaled_pv(-amount, -base*term, gap)
    return _scaled_pv(amount, -(base+shift)*term, gap)

def log_return(start: float, end: float) -> float:
    s, e = finite(start, "start"), finite(end, "end")
    if s <= 0 or e <= 0:
        raise ValueError("prices must be positive")
    # Retain the accurate relative-change formula near unity.
    if 0.5*s <= e <= 2*s:
        return math.log1p((e-s)/s)
    # Normalize first: the mantissa ratio is bounded, even for extreme prices.
    start_mantissa, start_exponent = math.frexp(s)
    end_mantissa, end_exponent = math.frexp(e)
    return (math.log(end_mantissa/start_mantissa)
            + (end_exponent-start_exponent)*math.log(2.0))

def power_elasticity(exponent: float) -> float:
    return finite(exponent, "exponent")

def stable_exponential_difference_quotient(x: float, step: float) -> float:
    x, h = finite(x, "x"), finite(step, "step")
    if h == 0:
        raise ValueError("step must be nonzero")
    point, delta = Fraction(x), Fraction(h)
    # Divide only after complete coefficient/exponent/gap scaling.
    exponent = point+delta if delta > 0 else point
    return _scaled_pv(1/abs(delta), exponent, abs(delta))

def centered_difference(function: Callable[[float], float], x: float, step: float = 1e-4) -> float:
    if not callable(function):
        raise TypeError("function must be callable")
    return _centered_difference(function, x, step)

if __name__ == "__main__":
    print("Derivative of 7e^(3x) at x=1:", exponential_derivative(1, 7, 3))
    print("Derivative of ln(1+2x) at x=2:", logarithm_derivative(2))
    print("Accumulated value:", accumulation(1000, 0.04, 5))
    print("Accumulation time derivative:", accumulation_time_derivative(1000, 0.04, 5))
    print("PV:", present_value(5000, 0.03, 4))
    print("PV rate derivative:", present_value_rate_derivative(5000, 0.03, 4))
    print("Exact PV change for +1 bp:", present_value_rate_shock(5000, 0.03, 4, 0.0001))
    print("Log return 100 to 103:", log_return(100, 103))
