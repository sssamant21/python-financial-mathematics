"""Book 02 Section 15.8: level sets and sensitivity interpretation."""
from decimal import Context, Decimal, localcontext
import json
import math
from fractions import Fraction

def number(value,name):
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        v=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

def future_value(principal,rate,years):
    p=number(principal,"principal")
    r=number(rate,"rate")
    t=number(years,"years")
    if p<=0 or t<0:
        raise ValueError("principal must be positive and years nonnegative")
    # Beyond this bound even the most extreme positive float cannot offset exp.
    if abs(r*t)>1500:
        raise ValueError("future value outside floating-point range")
    with localcontext(Context(prec=80)):
        scaled=Decimal(p)*(Decimal(r)*Decimal(t)).exp()
        result=float(scaled)
    if not result or not math.isfinite(result):
        raise ValueError("future value outside floating-point range")
    return result

def iso_value_slope(rate,years):
    r=number(rate,"rate")
    t=number(years,"years")
    if r==0 or t<0:
        raise ValueError("rate must be nonzero and years nonnegative")
    return number(-t/r,"iso-value slope")

def exact_unchanged_value_time(rate,years,rate_shock):
    r=number(rate,"rate")
    t=number(years,"years")
    dr=number(rate_shock,"rate shock")
    if t<0 or r==0:
        raise ValueError("invalid maturity or zero rate")
    new_rate=number(r+dr,"shocked rate")
    if new_rate==0:
        raise ValueError("invalid maturity or zero rate")
    # Preserve the represented numerator product before the final rounding.
    exact_time=Fraction(r)*Fraction(t)/Fraction(new_rate)
    if exact_time<0:
        raise ValueError("adjusted maturity outside nonnegative domain")
    try:
        new_time=float(exact_time)
    except OverflowError as exc:
        raise ValueError("adjusted maturity outside floating-point range") from exc
    if exact_time>0 and new_time==0:
        raise ValueError("positive adjusted maturity underflows to zero")
    return number(new_time,"adjusted maturity")

def portfolio_variance(weight1,weight2):
    w1=number(weight1,"weight1")
    w2=number(weight2,"weight2")
    return number(0.04*w1*w1+0.02*w1*w2+0.09*w2*w2,"variance")

def portfolio_gradient(weight1,weight2):
    w1=number(weight1,"weight1")
    w2=number(weight2,"weight2")
    return (number(0.08*w1+0.02*w2,"gradient"),
            number(0.02*w1+0.18*w2,"gradient"))

def iso_variance_slope(weight1,weight2):
    # Cancel the common decimal coefficient before testing for a vertical tangent.
    x=Fraction(number(weight1,"weight1"))
    y=Fraction(number(weight2,"weight2"))
    gx,gy=4*x+y,x+9*y
    if gy==0:
        raise ValueError("vertical tangent or critical point")
    try:
        return float(-gx/gy)
    except OverflowError as exc:
        raise ValueError("iso-variance slope outside floating-point range") from exc

def fully_invested_derivative(weight1,weight2):
    w1=number(weight1,"weight1")
    w2=number(weight2,"weight2")
    if not math.isclose(w1+w2,1,rel_tol=0,abs_tol=1e-12):
        raise ValueError("weights must sum to one")
    # Combine exact coefficient differences before rounding near the minimum.
    return float((3*Fraction(w1)-8*Fraction(w2))/50)

def assessment():
    r,t,dr=0.05,2.0,0.001
    base=future_value(1000,r,t)
    adjusted=exact_unchanged_value_time(r,t,dr)
    w1,w2=0.6,0.4
    return {
        "base_future_value":base,
        "iso_value_slope":iso_value_slope(r,t),
        "linear_time_adjustment":iso_value_slope(r,t)*dr,
        "exact_adjusted_maturity":adjusted,
        "exact_time_adjustment":adjusted-t,
        "revalued_future_value":future_value(1000,r+dr,adjusted),
        "portfolio_variance":portfolio_variance(w1,w2),
        "portfolio_gradient":portfolio_gradient(w1,w2),
        "unconstrained_iso_variance_slope":iso_variance_slope(w1,w2),
        "fully_invested_derivative":fully_invested_derivative(w1,w2),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
