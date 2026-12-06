"""Book 02 Section 15.2: partial derivatives of simple financial models."""
import json
import math
from section_15_01 import _scaled_exp

def finite(value,name):
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        v=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

def inputs(amount,annual_rate,years):
    a=finite(amount,"amount")
    r=finite(annual_rate,"annual rate")
    t=finite(years,"years")
    if a<0 or t<0:
        raise ValueError("amount and years must be nonnegative")
    return a,r,t

def future_value(amount,annual_rate,years):
    a,r,t=inputs(amount,annual_rate,years)
    try:
        return finite(_scaled_exp(a,r*t),"future value")
    except OverflowError as exc:
        raise ValueError("future value overflow") from exc

def present_value(amount,annual_rate,years):
    a,r,t=inputs(amount,annual_rate,years)
    try:
        return finite(_scaled_exp(a,-r*t),"present value")
    except OverflowError as exc:
        raise ValueError("present value overflow") from exc

def _partial(a, exponent, value, multiplier):
    if abs(value) >= 2.0**-1022 or not a or not multiplier:
        return value*multiplier
    # Below -2300 even two maximum binary64 factors cannot rescue the product.
    if exponent < -2300:
        return math.copysign(0.0,multiplier)
    from decimal import Decimal, localcontext
    with localcontext() as ctx:
        ctx.prec=80
        return float(Decimal(a)*Decimal(multiplier)*Decimal(exponent).exp())

def future_partials(amount,annual_rate,years):
    a,r,t=inputs(amount,annual_rate,years)
    value=future_value(a,r,t)
    return {"principal":future_value(1,r,t),
            "rate":finite(_partial(a,r*t,value,t),"rate partial"),
            "time":finite(_partial(a,r*t,value,r),"time partial")}

def present_partials(amount,annual_rate,years):
    a,r,t=inputs(amount,annual_rate,years)
    value=present_value(a,r,t)
    return {"cash_flow":present_value(1,r,t),
            "rate":finite(_partial(a,-r*t,value,-t),"rate partial"),
            "time":finite(_partial(a,-r*t,value,-r),"time partial")}

def centered_rate_difference(fn,amount,annual_rate,years,step=1e-5):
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
    high,low=fn(amount,up,years),fn(amount,down,years)
    # Only the two strictly monotone models rule out a true flat response.
    if (fn is future_value or fn is present_value) and amount>0 and years>0 and high==low:
        raise ValueError("indistinguishable endpoint valuations; try a larger step")
    return finite((high-low)/span,
                  "centered rate difference")

def assessment():
    amount,rate,years=1000.0,0.05,2.0
    fv=future_value(amount,rate,years)
    fv_higher=future_value(amount,rate+0.01,years)
    return {"future_value":fv,"future_partials":future_partials(amount,rate,years),
            "present_value":present_value(amount,rate,years),
            "present_partials":present_partials(amount,rate,years),
            "first_order_rate_change":future_partials(amount,rate,years)["rate"]*0.01,
            "exact_rate_change":fv_higher-fv,
            "centered_future_rate_derivative":
                centered_rate_difference(future_value,amount,rate,years),
            "centered_present_rate_derivative":
                centered_rate_difference(present_value,amount,rate,years),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
