"""Book 02 Section 15.2: partial derivatives of simple financial models."""
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from typing import TypedDict
import json
import math
from section_15_01 import _scaled_exp

def finite(value: object, name: str) -> float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        v=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

def inputs(amount: float, annual_rate: float, years: float) -> tuple[float, float, float]:
    a=finite(amount,"amount")
    r=finite(annual_rate,"annual rate")
    t=finite(years,"years")
    if a<0 or t<0:
        raise ValueError("amount and years must be nonnegative")
    return a,r,t

def future_value(amount: float, annual_rate: float, years: float) -> float:
    a,r,t=inputs(amount,annual_rate,years)
    try:
        return finite(_scaled_exp(a,r*t),"future value")
    except OverflowError as exc:
        raise ValueError("future value overflow") from exc

def present_value(amount: float, annual_rate: float, years: float) -> float:
    a,r,t=inputs(amount,annual_rate,years)
    try:
        return finite(_scaled_exp(a,-r*t),"present value")
    except OverflowError as exc:
        raise ValueError("present value overflow") from exc

def _partial(a: float, exponent: float, value: float, multiplier: float) -> float:
    if abs(value) >= 2.0**-1022 or not a or not multiplier:
        return value*multiplier
    # Below -2300 even two maximum binary64 factors cannot rescue the product.
    if exponent < -2300:
        return math.copysign(0.0,multiplier)
    with localcontext(Context(prec=80)):
        return float(Decimal(a)*Decimal(multiplier)*Decimal(exponent).exp())

def future_partials(amount: float, annual_rate: float, years: float) -> dict[str, float]:
    a,r,t=inputs(amount,annual_rate,years)
    value=future_value(a,r,t)
    return {"principal":future_value(1,r,t),
            "rate":finite(_partial(a,r*t,value,t),"rate partial"),
            "time":finite(_partial(a,r*t,value,r),"time partial")}

def present_partials(amount: float, annual_rate: float, years: float) -> dict[str, float]:
    a,r,t=inputs(amount,annual_rate,years)
    value=present_value(a,r,t)
    return {"cash_flow":present_value(1,r,t),
            "rate":finite(_partial(a,-r*t,value,-t),"rate partial"),
            "time":finite(_partial(a,-r*t,value,-r),"time partial")}

def centered_rate_difference(
    fn: Callable[[float, float, float], float], amount: float,
    annual_rate: float, years: float, step: float = 1e-5,
) -> float:
    h=finite(step,"step")
    if h<=0:
        raise ValueError("step must be positive")
    r=finite(annual_rate,"annual rate")
    up,down=r+h,r-h
    if not math.isfinite(up) or not math.isfinite(down) or up==r or down==r:
        raise ValueError("step must produce finite distinct rate perturbations")
    # Rounded endpoints need not be exactly two requested steps apart.
    span=up-down
    if not math.isfinite(span):
        raise OverflowError("finite-difference denominator exceeds float range")
    high = finite(fn(amount,up,years), "upper value")
    low = finite(fn(amount,down,years), "lower value")
    # Only the two strictly monotone models rule out a true flat response.
    if (fn is future_value or fn is present_value) and amount>0 and years>0 and high==low:
        raise ValueError("indistinguishable endpoint valuations; try a larger step")
    # Subtraction can overflow even when the final slope fits.
    if not math.isfinite(high-low):
        return float((Fraction(high)-Fraction(low))/Fraction(span))
    return finite((high-low)/span, "centered rate difference")

class Assessment(TypedDict):
    future_value: float
    future_partials: dict[str, float]
    present_value: float
    present_partials: dict[str, float]
    first_order_rate_change: float
    exact_rate_change: float
    first_order_present_rate_change: float
    exact_present_rate_change: float
    centered_future_rate_derivative: float
    centered_present_rate_derivative: float
    runtime_certified: bool
    independent_review_completed: bool

def assessment() -> Assessment:
    amount,rate,years=1000.0,0.05,2.0
    fv=future_value(amount,rate,years)
    fv_higher=future_value(amount,rate+0.01,years)
    return {"future_value":fv,"future_partials":future_partials(amount,rate,years),
            "present_value":present_value(amount,rate,years),
            "present_partials":present_partials(amount,rate,years),
            "first_order_rate_change":future_partials(amount,rate,years)["rate"]*0.01,
            "exact_rate_change":fv_higher-fv,
            "first_order_present_rate_change":present_partials(amount,rate,years)["rate"]*0.01,
            "exact_present_rate_change":present_value(amount,rate+0.01,years)-present_value(amount,rate,years),
            "centered_future_rate_derivative":
                centered_rate_difference(future_value,amount,rate,years),
            "centered_present_rate_derivative":
                centered_rate_difference(present_value,amount,rate,years),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
