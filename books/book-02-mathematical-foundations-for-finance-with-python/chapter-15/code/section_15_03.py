"""Book 02 Section 15.3: total differentials and the chain rule."""
import json
import math
from fractions import Fraction
from section_15_01 import _scaled_exp

def finite(value,name):
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def future_value(principal,annual_rate,years):
    p=finite(principal,"principal")
    r=finite(annual_rate,"annual rate")
    t=finite(years,"years")
    if p<0 or t<0:
        raise ValueError("principal and years must be nonnegative")
    try:
        return finite(_scaled_exp(p,r*t),"future value")
    except OverflowError as exc:
        raise ValueError("future value overflow") from exc

def total_differential(principal,annual_rate,years,d_principal,d_rate,d_years):
    p=finite(principal,"principal")
    r=finite(annual_rate,"annual rate")
    t=finite(years,"years")
    dp=finite(d_principal,"principal increment")
    dr=finite(d_rate,"rate increment")
    dt=finite(d_years,"time increment")
    base=future_value(p,r,t)
    # Combine the directional terms before converting back to binary64.
    direction=Fraction(t)*Fraction(dr)+Fraction(r)*Fraction(dt)
    if (p and base < 2.0**-1022) or (p and dp and direction and (dp < 0) != (direction < 0)):
        # Factor out growth before rounding; three binary64 factors cannot
        # rescue exp(-3000) even at the smallest subnormal output.
        from decimal import Decimal, localcontext
        coefficient=Fraction(dp)+Fraction(p)*direction
        if not coefficient or r*t < -3000:
            return 0.0
        with localcontext() as ctx:
            ctx.prec=90
            scale=Decimal(coefficient.numerator)/Decimal(coefficient.denominator)
            return finite(float(scale*Decimal(r*t).exp()),"total differential")
    try:
        result=float(Fraction(_scaled_exp(dp,r*t))+Fraction(base)*direction)
    except OverflowError as exc:
        raise ValueError("total differential overflow") from exc
    return finite(result,
                  "total differential")

def scenario_change(principal,annual_rate,years,d_principal,d_rate,d_years):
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
        if dp and delta and (dp < 0) != (delta < 0):
            # Combine the linear terms exactly, then retain curvature even
            # when the shock is too small to change the rounded principal.
            shifted=Fraction(p)+Fraction(dp)
            term=delta
            change=Fraction(dp)+shifted*term
            for k in range(2,19):
                term=term*delta/k
                change+=shifted*term
            if not change or r*t < -3000:
                return 0.0
            from decimal import Decimal, localcontext
            with localcontext() as ctx:
                ctx.prec=90
                amount=Decimal(change.numerator)/Decimal(change.denominator)
                return finite(float(amount*Decimal(r*t).exp()),"scenario change")
        change=math.fsum((dp,(p+dp)*math.expm1(float(delta))))
        return finite(_scaled_exp(change,r*t),"exact scenario change")
    if dp and (dp < 0) != (delta < 0) and abs(delta) <= 1500:
        # Opposing changes can also cancel outside the small-shock series.
        from decimal import Decimal, localcontext
        with localcontext() as ctx:
            ctx.prec=90
            shift=Decimal(delta.numerator)/Decimal(delta.denominator)
            diff=(Decimal(p)+Decimal(dp))*shift.exp()-Decimal(p)
            if r*t < -3000:
                return 0.0
            if p:
                return finite(float(diff*Decimal(r*t).exp()),"scenario change")
    return finite(shocked-base,
                  "exact scenario change")

def polynomial_value(x,y):
    x=finite(x,"x")
    y=finite(y,"y")
    return finite(x*x*y+3*y*y,"polynomial value")

def polynomial_differential(x,y,dx,dy):
    x=finite(x,"x")
    y=finite(y,"y")
    dx=finite(dx,"dx")
    dy=finite(dy,"dy")
    return finite(2*x*y*dx+(x*x+6*y)*dy,"polynomial differential")

def assessment():
    args=(1000,0.05,2,100,0.01,0.5)
    approximate=total_differential(*args)
    exact=scenario_change(*args)
    return {
        "base_value":future_value(1000,0.05,2),
        "shocked_value":future_value(1100,0.06,2.5),
        "total_differential":approximate,
        "exact_scenario_change":exact,
        "path_derivative_at_zero":approximate,
        "linearization_error_exact_minus_approximate":exact-approximate,
        "polynomial_differential":polynomial_differential(2,1,0.1,-0.05),
        "polynomial_exact_change":
            polynomial_value(2.1,0.95)-polynomial_value(2,1),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
