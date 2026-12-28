"""Section 8.1: the derivative as a limit."""
import math
from collections.abc import Callable
from fractions import Fraction
from decimal import Context, Decimal, localcontext, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow

def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside finite float range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x

def quadratic(x: float) -> float:
    x = finite(x, "x")
    return finite(x*x, "quadratic result")

def quadratic_derivative(x: float) -> float:
    return finite(2*finite(x, "x"), "quadratic derivative")

def _difference_points(function: Callable[[float], float], x: float, step: float, centered: bool) -> tuple[float, float, Fraction]:
    x, h = finite(x, "x"), finite(step, "step")
    if not callable(function):
        raise TypeError("function must be callable")
    if h == 0:
        raise ValueError("step must be nonzero")
    up = x+h
    down = x-h if centered else x
    if (not math.isfinite(up) or not math.isfinite(down)
            or up == x or (centered and down == x)):
        raise ValueError("step must produce finite distinct perturbations")
    return up, down, Fraction(h)*(2 if centered else 1)


def _difference_result(first: float, second: float, denominator: Fraction) -> float:
    if first == second:
        return (first-second) * (-1. if denominator < 0 else 1.)
    try:
        result = float((Fraction(first)-Fraction(second))/denominator)
    except OverflowError as exc:
        raise ValueError("difference estimate outside finite float range") from exc
    return finite(result, "difference estimate")


def forward_difference(function: Callable[[float], float], x: float, step: float) -> float:
    up, base, denominator = _difference_points(function, x, step, False)
    first = finite(function(up), "f(x+h)")
    second = finite(function(base), "f(x)")
    return _difference_result(first, second, denominator)


def centered_difference(function: Callable[[float], float], x: float, step: float) -> float:
    up, down, denominator = _difference_points(function, x, step, True)
    first = finite(function(up), "f(x+h)")
    second = finite(function(down), "f(x-h)")
    return _difference_result(first, second, denominator)

def _pv_inputs(amount: float, rate: float, years: float) -> tuple[float, float, float]:
    c, r, t = finite(amount, "amount"), finite(rate, "rate"), finite(years, "years")
    if c < 0 or t < 0:
        raise ValueError("amount and years must be nonnegative")
    return c, r, t


def _pv_result(value: Fraction | Decimal) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError("PV result outside finite float range") from exc
    return finite(result, "PV result")


def _scaled_pv(coefficient: Fraction, exponent: Fraction, gap: Fraction | None = None) -> float:
    # Coefficients and gaps from the finite binary64 inputs are bounded.
    # Neither can offset an exponent beyond this conservative cutoff.
    if exponent > 10000:
        raise ValueError("PV result outside finite float range")
    if exponent < -10000:
        return -0. if coefficient < 0 else 0.
    if exponent == 0 and gap is None:
        return _pv_result(coefficient)
    with localcontext(Context(prec=1300,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        def dec(value: Fraction) -> Decimal:
            return Decimal(value.numerator)/Decimal(value.denominator)
        difference = Decimal(1) if gap is None or gap > 10000 else 1-(-dec(gap)).exp()
        result = dec(coefficient)*dec(exponent).exp()*difference
        return _pv_result(result)


def present_value(amount: float, rate: float, years: float) -> float:
    c, r, t = _pv_inputs(amount, rate, years)
    if c == 0 or t == 0:
        return c
    return _scaled_pv(Fraction(c), -Fraction(r)*Fraction(t))


def present_value_derivative(amount: float, rate: float, years: float) -> float:
    t = finite(years, "years")
    c, r, t = _pv_inputs(amount, rate, t)
    if c == 0 or t == 0:
        return -t*c
    return _scaled_pv(-Fraction(t)*Fraction(c), -Fraction(r)*Fraction(t))


def stable_present_value_difference_quotient(amount: float, rate: float, years: float, step: float) -> float:
    h = finite(step, "step")
    if h == 0:
        raise ValueError("step must be nonzero")
    t = finite(years, "years")
    c, r, t = _pv_inputs(amount, rate, t)
    if c == 0 or t == 0:
        return -t*c
    a, rate_q, time_q, step_q = map(Fraction, (c, r, t, h))
    gap = abs(time_q*step_q)
    # Factor out the larger of the two exact prices. For a negative step,
    # combine the rate shift before forming either large exponent.
    exponent = -rate_q*time_q if h > 0 else -(rate_q+step_q)*time_q
    return _scaled_pv(-a/abs(step_q), exponent, gap)

def profit(quantity: float) -> float:
    q = finite(quantity, "quantity")
    if q < 0:
        raise ValueError("quantity must be nonnegative")
    quantity_q = Fraction(q)
    try:
        return float(12*quantity_q - quantity_q**2/50 - 500)
    except OverflowError as exc:
        raise ValueError("profit outside finite float range") from exc

def marginal_profit(quantity: float) -> float:
    q = finite(quantity, "quantity")
    if q < 0:
        raise ValueError("quantity must be nonnegative")
    return float(12 - Fraction(q)/25)

if __name__ == "__main__":
    print("Quadratic derivative at x=3:", quadratic_derivative(3))
    for h in (0.1, 0.01, 0.0001):
        print("step:", h, "forward:", forward_difference(quadratic, 3, h),
              "centered:", centered_difference(quadratic, 3, h))
    print("PV:", present_value(1000, 0.05, 3))
    print("PV derivative:", present_value_derivative(1000, 0.05, 3))
    print("PV stable difference quotient:", stable_present_value_difference_quotient(1000, 0.05, 3, 1e-6))
    print("Marginal profit at 100:", marginal_profit(100))
    print("One more unit at 100:", profit(101) - profit(100))
    print("Centered difference of abs at zero:", centered_difference(abs, 0, 0.01))
