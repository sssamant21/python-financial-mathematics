"""Book 02 Section 15.7: multivariable Taylor scenario approximations."""
import json
import math
from decimal import Context, Decimal, localcontext
from fractions import Fraction as F
from typing import TypedDict

def number(value: object, name: str) -> float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        v=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} is outside floating-point range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

def inputs(amount: float, rate: float, years: float) -> tuple[float, float, float]:
    a=number(amount,"amount")
    r=number(rate,"rate")
    t=number(years,"years")
    if a<0 or t<0:
        raise ValueError("amount and years must be nonnegative")
    return a,r,t

def _sign(discount: bool) -> int:
    if type(discount) is not bool:
        raise TypeError("discount must be boolean")
    return -1 if discount else 1


def _level(amount: float, exponent: F) -> F:
    # Preserve the unrounded level for the Taylor terms. Even five maximum
    # binary64 factors cannot offset decay beyond this cutoff.
    if amount == 0 or exponent < -4500:
        return F(0)
    if exponent > 1500:
        raise ValueError("valuation overflow")
    with localcontext(Context(prec=100)):
        z = Decimal(exponent.numerator)/Decimal(exponent.denominator)
        return F(Decimal(amount)*z.exp())


def _rounded(result: F) -> float:
    try:
        return float(result)
    except OverflowError as exc:
        raise ValueError("scenario result outside floating-point range") from exc


def valuation(amount: float, rate: float, years: float, discount: bool = False) -> float:
    a, r, t = inputs(amount, rate, years)
    return _rounded(_level(a, _sign(discount)*F(r)*F(t)))


def taylor_changes(amount: float, rate: float, years: float, rate_shock: float,
                   time_shock: float, discount: bool = False) -> dict[str, float]:
    a, r, t = inputs(amount, rate, years)
    dr = number(rate_shock, "rate shock")
    dt = number(time_shock, "time shock")
    inputs(a, r+dr, t+dt)
    sign = _sign(discount)
    exponent = sign*F(r)*F(t)
    first = sign*(F(t)*F(dr)+F(r)*F(dt))
    cross = sign*F(dr)*F(dt)
    shift = first+cross
    correction = first*first/2+cross
    base = _level(a, exponent)
    shocked = _level(a, exponent+shift)
    linear = base*first
    quadratic = base*correction
    second = linear+quadratic
    exact = shocked-base
    if abs(shift) <= F(1, 100):
        # Evaluate exp(shift)-1 directly to retain changes and errors far
        # below the precision of either reported level.
        term = change = shift
        for degree in range(2, 25):
            term = term*shift/degree
            change += term
        exact = base*change
    first_error = _rounded(linear-exact)
    second_error = _rounded(second-exact)
    return {"base": _rounded(base), "shocked": _rounded(shocked),
            "first_order_change": _rounded(linear),
            "quadratic_correction": _rounded(quadratic),
            "second_order_change": _rounded(second),
            "exact_change": _rounded(exact),
            "first_order_error": first_error, "second_order_error": second_error,
            "first_order_absolute_error": abs(first_error),
            "second_order_absolute_error": abs(second_error)}


def polynomial(x: float, y: float) -> float:
    x=number(x,"x")
    y=number(y,"y")
    return number(x*x+3*x*y+2*y*y,"polynomial")

class Assessment(TypedDict):
    polynomial_base: float
    polynomial_first_order_change: float
    polynomial_second_order_change: float
    polynomial_exact_change: float
    future_value: dict[str, float]
    present_value: dict[str, float]
    half_shock_future_value: dict[str, float]
    half_shock_present_value: dict[str, float]
    runtime_certified: bool
    independent_review_completed: bool


def assessment() -> Assessment:
    dx, dy = 0.1, -0.2
    linear = 8*dx + 11*dy
    correction = dx*dx + 3*dx*dy + 2*dy*dy
    return {
        "polynomial_base":polynomial(1,2),
        "polynomial_first_order_change":linear,
        "polynomial_second_order_change":linear+correction,
        "polynomial_exact_change":number(polynomial(1.1,1.8)-polynomial(1,2),
                                         "polynomial change"),
        "future_value":taylor_changes(1000,0.05,2,0.01,0.5),
        "present_value":taylor_changes(1000,0.05,2,0.01,0.5,discount=True),
        "half_shock_future_value":taylor_changes(1000,0.05,2,0.005,0.25),
        "half_shock_present_value":taylor_changes(1000,0.05,2,0.005,0.25,discount=True),
        "runtime_certified":False,
        "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
