"""Section 8.3: product and quotient derivatives with financial examples."""
import math
from collections.abc import Callable
from section_8_01 import centered_difference as _centered_difference
from fractions import Fraction
from decimal import Context, Decimal, localcontext, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow

def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric (excluding bool)")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside finite float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def _derivative_result(value: Fraction | Decimal) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError("derivative outside finite float range") from exc
    return finite(result, "derivative")


def product_derivative(u: Callable[[float], float], du: Callable[[float], float], v: Callable[[float], float], dv: Callable[[float], float], x: float) -> float:
    x = finite(x, "x")
    # Preserve the public callback order and evaluate every required value once.
    left_slope = Fraction(finite(du(x), "du"))
    right = Fraction(finite(v(x), "v"))
    left = Fraction(finite(u(x), "u"))
    right_slope = Fraction(finite(dv(x), "dv"))
    return _derivative_result(left_slope*right + left*right_slope)


def quotient_derivative(u: Callable[[float], float], du: Callable[[float], float], v: Callable[[float], float], dv: Callable[[float], float], x: float) -> float:
    x = finite(x, "x")
    denominator = Fraction(finite(v(x), "v"))
    if denominator == 0:
        raise ValueError("denominator must be nonzero")
    left_slope = Fraction(finite(du(x), "du"))
    left = Fraction(finite(u(x), "u"))
    right_slope = Fraction(finite(dv(x), "dv"))
    return _derivative_result(
        (left_slope*denominator-left*right_slope)/(denominator*denominator))

def revenue(q: float) -> float:
    q = finite(q, "quantity")
    if q < 0 or q > 400:
        raise ValueError("quantity must be in [0,400]")
    return float(3*Fraction(q)*(400-Fraction(q))/10)

def marginal_revenue(q: float) -> float:
    q = finite(q, "quantity")
    if q < 0 or q > 400:
        raise ValueError("quantity must be in [0,400]")
    return float(3*(200-Fraction(q))/5)

def _financial_result(value: Fraction | Decimal) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError("financial result outside finite float range") from exc
    return finite(result, "financial result")


def average_cost(q: float) -> float:
    q = finite(q, "quantity")
    if q <= 0:
        raise ValueError("quantity must be positive")
    quantity = Fraction(q)
    return _financial_result(500/quantity + 10 + Fraction(0.1)*quantity)


def average_cost_derivative(q: float) -> float:
    q = finite(q, "quantity")
    if q <= 0:
        raise ValueError("quantity must be positive")
    quantity = Fraction(q)
    return _financial_result(Fraction(0.1)-500/(quantity*quantity))


def _coverage_terms(t: float) -> tuple[Fraction, Fraction]:
    time = Fraction(finite(t, "time"))
    denominator = 50+3*time
    if denominator == 0:
        raise ValueError("liabilities denominator is zero")
    return time, denominator


def coverage_ratio(t: float) -> float:
    time, denominator = _coverage_terms(t)
    return _financial_result((100+8*time)/denominator)


def coverage_ratio_derivative(t: float) -> float:
    _, denominator = _coverage_terms(t)
    return _financial_result(100/(denominator*denominator))

def _scaled_payment(coefficient: Fraction, exponent: Fraction) -> float:
    if coefficient == 0:
        return 0.
    if exponent == 0:
        return _financial_result(coefficient)
    # A coefficient made from these finite binary64 payment/rate inputs
    # cannot compensate for an exponent beyond this coarse bound.
    if exponent > 5000:
        raise ValueError("discounted result outside finite float range")
    if exponent < -5000:
        return -0. if coefficient < 0 else 0.
    with localcontext(Context(prec=1100,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        factor = (Decimal(exponent.numerator)/Decimal(exponent.denominator)).exp()
        result = Decimal(coefficient.numerator)*factor/Decimal(coefficient.denominator)
        return _financial_result(result)


def discounted_value(t: float, rate: float, payment: Callable[[float], float], payment_derivative: Callable[[float], float]) -> float:
    t, r = finite(t, "time"), finite(rate, "rate")
    if t < 0:
        raise ValueError("time must be nonnegative")
    amount = finite(payment(t), "payment")
    if amount == 0:
        return amount
    return _scaled_payment(Fraction(amount), -Fraction(r)*Fraction(t))


def discounted_value_derivative(t: float, rate: float, payment: Callable[[float], float], payment_derivative: Callable[[float], float]) -> float:
    t, r = finite(t, "time"), finite(rate, "rate")
    if t < 0:
        raise ValueError("time must be nonnegative")
    slope = Fraction(finite(payment_derivative(t), "payment derivative"))
    amount = Fraction(finite(payment(t), "payment"))
    coefficient = slope-Fraction(r)*amount
    return _scaled_payment(coefficient, -Fraction(r)*Fraction(t))

def centered_difference(function: Callable[[float], float], x: float, step: float = 1e-4) -> float:
    return _centered_difference(function, x, step)

if __name__ == "__main__":
    print("Product derivative at x=2:", product_derivative(lambda x:x*x, lambda x:2*x, lambda x:3*x+1, lambda x:3, 2))
    print("Quotient derivative at x=2:", quotient_derivative(lambda x:x*x+1, lambda x:2*x, lambda x:x+2, lambda x:1, 2))
    print("Marginal revenue at q=100:", marginal_revenue(100))
    print("Average cost derivative at q=100:", average_cost_derivative(100))
    print("Coverage ratio derivative at t=0:", coverage_ratio_derivative(0))
    print("Discounted payment derivative:", discounted_value_derivative(3, 0.05, lambda t:100+2*t, lambda t:2))
    print("One-unit revenue change:", revenue(101)-revenue(100))
    print("Average cost at q=100:", average_cost(100))
