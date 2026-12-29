"""Section 8.4: chain rule and financial sensitivity."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow
from fractions import Fraction
from section_8_01 import _scaled_pv
from section_8_01 import centered_difference as _centered_difference

def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} is outside finite float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def chain_derivative(outer_derivative: Callable[[float], float], inner: Callable[[float], float], inner_derivative: Callable[[float], float], x: float) -> float:
    if not all(callable(fn) for fn in (outer_derivative, inner, inner_derivative)):
        raise TypeError("all function arguments must be callable")
    x = finite(x, "x")
    result = finite(outer_derivative(finite(inner(x), "inner(x)")), "outer derivative") * finite(inner_derivative(x), "inner derivative")
    return finite(result, "chain derivative")

def nested_power_derivative(x: float) -> float:
    x = finite(x, "x")
    if x == 0:
        return x
    point = Fraction(x)
    try:
        result = float(24*point*(3*point*point+2)**3)
    except OverflowError as exc:
        raise OverflowError("nested derivative overflow") from exc
    if not math.isfinite(result):
        raise OverflowError("nested derivative overflow")
    return result

def rate_from_factor(z: float) -> float:
    return 0.03+0.002*finite(z, "factor")

def _variable_rate_inputs(amount: float, years: float, factor: float) -> tuple[float, float, float]:
    c, t, z = finite(amount, "amount"), finite(years, "years"), finite(factor, "factor")
    if c < 0 or t < 0:
        raise ValueError("amount and years must be nonnegative")
    # Retain the public affine-rate helper's two binary64 roundings.
    return c, t, rate_from_factor(z)

def variable_rate_pv(amount: float, years: float, factor: float) -> float:
    c, t, rate = _variable_rate_inputs(amount, years, factor)
    if c == 0 or t == 0:
        return c
    return _scaled_pv(Fraction(c), -Fraction(t)*Fraction(rate))

def variable_rate_pv_derivative(amount: float, years: float, factor: float) -> float:
    t = finite(years, "years")
    c, t, rate = _variable_rate_inputs(amount, t, factor)
    if c == 0 or t == 0:
        return -t*c*0.002
    # Combine all sensitivity coefficients before any binary64 rounding.
    coefficient = -Fraction(t)*Fraction(c)*Fraction(0.002)
    return _scaled_pv(coefficient, -Fraction(t)*Fraction(rate))

def nominal_rate(z: float) -> float:
    return 0.04+0.001*finite(z, "factor")

def _discrete_inputs(principal: float, periods_per_year: int, years: float, factor: float) -> tuple[float, float, float]:
    p, t, z = finite(principal, "principal"), finite(years, "years"), finite(factor, "factor")
    if type(periods_per_year) is not int or periods_per_year < 1:
        raise ValueError("periods_per_year must be a positive integer")
    if p < 0 or t < 0:
        raise ValueError("principal and years must be nonnegative")
    # Preserve the existing rounded nominal rate, division and base addition.
    rate = nominal_rate(z)
    try:
        period_rate = rate/periods_per_year
    except OverflowError:
        # The count alone exceeds float conversion range. Its exact integer
        # denominator still gives a finite quotient, since the rate is finite.
        period_rate = float(Fraction(rate)/periods_per_year)
    base = 1+period_rate
    if base <= 0:
        raise ValueError("compounding base must be positive")
    return p, t, base

def _discrete_result(value: Fraction | Decimal) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError("FV result outside finite float range") from exc
    return finite(result, "FV result")

def _scaled_discrete(coefficient: Fraction, base: float, exponent: Fraction) -> float:
    if base == 1 or exponent == 0:
        return _discrete_result(coefficient)
    with localcontext(Context(prec=1300,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        def dec(value: Fraction) -> Decimal:
            return Decimal(value.numerator)/Decimal(value.denominator)
        log_power = dec(exponent)*Decimal.from_float(base).ln()
        # Nonzero coefficients here lie between 2^-2158 and 2^2039.
        # Neither can offset these conservative log-power bounds.
        if log_power > 10000:
            raise ValueError("FV result outside finite float range")
        if log_power < -10000:
            return 0.0
        return _discrete_result(dec(coefficient)*log_power.exp())

def discrete_future_value(principal: float, periods_per_year: int, years: float, factor: float) -> float:
    p, t, base = _discrete_inputs(principal, periods_per_year, years, factor)
    if p == 0 or t == 0:
        return p
    exponent = Fraction(periods_per_year)*Fraction(t)
    return _scaled_discrete(Fraction(p), base, exponent)

def discrete_future_value_derivative(principal: float, periods_per_year: int, years: float, factor: float) -> float:
    p, t, base = _discrete_inputs(principal, periods_per_year, years, factor)
    if p == 0 or t == 0:
        return p*t*0.001
    exponent = Fraction(periods_per_year)*Fraction(t)-1
    coefficient = Fraction(p)*Fraction(t)*Fraction(0.001)
    return _scaled_discrete(coefficient, base, exponent)

def price(t: float) -> float:
    t = finite(t, "time")
    if t <= -50:
        raise ValueError("price model requires t > -50")
    # Retain the two rounded affine-base operations used by log_price_growth.
    base = 1+0.02*t
    try:
        result = float(100*Fraction(base)**3)
    except OverflowError as exc:
        raise OverflowError("price overflow") from exc
    if not math.isfinite(result):
        raise OverflowError("price overflow")
    return result

def log_price_growth(t: float) -> float:
    t = finite(t, "time")
    if t <= -50:
        raise ValueError("price model requires t > -50")
    return 0.06/(1+0.02*t)

def centered_difference(function: Callable[[float], float], x: float, step: float = 1e-4) -> float:
    # Retain this entry point's callable-before-controls validation precedence.
    if not callable(function):
        raise TypeError("function must be callable")
    return _centered_difference(function, x, step)

if __name__ == "__main__":
    print("Nested power derivative at x=2:", nested_power_derivative(2))
    print("Variable-rate PV at z=1:", variable_rate_pv(1000, 4, 1))
    print("Variable-rate PV sensitivity at z=1:", variable_rate_pv_derivative(1000, 4, 1))
    print("Discrete FV at z=1:", discrete_future_value(2000, 12, 2, 1))
    print("Discrete FV sensitivity at z=1:", discrete_future_value_derivative(2000, 12, 2, 1))
    print("Log-price growth at t=3:", log_price_growth(3))
