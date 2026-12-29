"""Book 02 Section 15.3: total differentials and the chain rule."""
import json
from decimal import Context, Decimal, localcontext
from typing import TypedDict
import math
from fractions import Fraction
from section_15_02 import finite as finite, future_value as future_value


def _scale(coefficient: Fraction, exponent: float) -> float:
    # Even three maximum binary64 factors cannot offset this decay.
    if not coefficient or exponent < -3000:
        return 0.0
    if exponent > 3000:
        raise ValueError("scaled result outside floating-point range")
    with localcontext(Context(prec=90)):
        amount = Decimal(coefficient.numerator) / Decimal(coefficient.denominator)
        return finite(float(amount * Decimal(exponent).exp()), "scaled result")


def total_differential(
    principal: float, annual_rate: float, years: float,
    d_principal: float, d_rate: float, d_years: float,
) -> float:
    p=finite(principal,"principal")
    r=finite(annual_rate,"annual rate")
    t=finite(years,"years")
    dp=finite(d_principal,"principal increment")
    dr=finite(d_rate,"rate increment")
    dt=finite(d_years,"time increment")
    future_value(p,r,t)  # Validate the base point.
    direction = Fraction(t)*Fraction(dr) + Fraction(r)*Fraction(dt)
    return _scale(Fraction(dp) + Fraction(p)*direction, r*t)


def scenario_change(
    principal: float, annual_rate: float, years: float,
    d_principal: float, d_rate: float, d_years: float,
) -> float:
    p=finite(principal,"principal")
    r=finite(annual_rate,"annual rate")
    t=finite(years,"years")
    dp=finite(d_principal,"principal increment")
    dr=finite(d_rate,"rate increment")
    dt=finite(d_years,"time increment")
    shocked=future_value(p+dp,r+dr,t+dt)
    base=future_value(p,r,t)
    # Keep increments separate when adding them would erase the shock.
    delta=Fraction(t)*Fraction(dr)+Fraction(r)*Fraction(dt)+Fraction(dr)*Fraction(dt)
    if abs(delta)<Fraction(1,100):
        # Delay binary64 rounding until after growth. Combine the linear
        # terms exactly and retain curvature when the linear terms cancel.
        shifted = Fraction(p) + Fraction(dp)
        term = delta
        change = Fraction(dp) + shifted*term
        for k in range(2, 19):
            term = term*delta/k
            change += shifted*term
        return _scale(change, r*t)
    if dp and (dp < 0) != (delta < 0) and abs(delta) <= 1500:
        # Opposing changes can also cancel outside the small-shock series.
        with localcontext(Context(prec=90)):
            shift=Decimal(delta.numerator)/Decimal(delta.denominator)
            diff=(Decimal(p)+Decimal(dp))*shift.exp()-Decimal(p)
            if r*t < -3000:
                return 0.0
            if p:
                return finite(float(diff*Decimal(r*t).exp()),"scenario change")
    return finite(shocked-base,
                  "exact scenario change")

def polynomial_value(x: float, y: float) -> float:
    x=finite(x,"x")
    y=finite(y,"y")
    return finite(x*x*y+3*y*y,"polynomial value")

def polynomial_differential(x: float, y: float, dx: float, dy: float) -> float:
    x=finite(x,"x")
    y=finite(y,"y")
    dx=finite(dx,"dx")
    dy=finite(dy,"dy")
    return finite(2*x*y*dx+(x*x+6*y)*dy,"polynomial differential")

class Assessment(TypedDict):
    base_value: float
    shocked_value: float
    total_differential: float
    exact_scenario_change: float
    path_derivative_at_zero: float
    linearization_error_exact_minus_approximate: float
    discounted_differential: float
    discounted_exact_change: float
    discounted_path_derivative_at_zero: float
    polynomial_differential: float
    polynomial_exact_change: float
    runtime_certified: bool
    independent_review_completed: bool


def assessment() -> Assessment:
    discount = (1000, -0.05, 2, 100, -0.01, 0.5)
    args=(1000,0.05,2,100,0.01,0.5)
    approximate=total_differential(*args)
    exact=scenario_change(*args)
    return {
        "base_value":future_value(1000,0.05,2),
        "shocked_value":future_value(1100,0.06,2.5),
        "total_differential":approximate,
        "exact_scenario_change":exact,
        "path_derivative_at_zero":145*math.exp(0.1),
        "discounted_differential":total_differential(*discount),
        "discounted_exact_change":scenario_change(*discount),
        "discounted_path_derivative_at_zero":55*math.exp(-0.1),
        "linearization_error_exact_minus_approximate":exact-approximate,
        "polynomial_differential":polynomial_differential(2,1,0.1,-0.05),
        "polynomial_exact_change":
            polynomial_value(2.1,0.95)-polynomial_value(2,1),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
