"""Book 02 Section 15.7: multivariable Taylor scenario approximations."""
import json
import math

def number(value,name):
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        v=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} is outside floating-point range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

def inputs(amount,rate,years):
    a=number(amount,"amount")
    r=number(rate,"rate")
    t=number(years,"years")
    if a<0 or t<0:
        raise ValueError("amount and years must be nonnegative")
    return a,r,t

def valuation(amount,rate,years,discount=False):
    a,r,t=inputs(amount,rate,years)
    sign=-1 if discount else 1
    try:
        if sign*r*t < -1500:
            return 0.0  # Below half the smallest subnormal even at maximum amount.
        if a==0:
            return 0.0
        if sign*r*t > 1500:
            raise ValueError("valuation overflow")
        if abs(r*t)>700 or math.log(a)+sign*r*t>709:
            from decimal import Decimal, localcontext
            with localcontext() as ctx:
                ctx.prec=100
                return number(float(Decimal(a)*(sign*Decimal(r)*Decimal(t)).exp()),"valuation")
        return number(a*math.exp(sign*r*t),"valuation")
    except OverflowError as exc:
        raise ValueError("valuation overflow") from exc

def taylor_changes(amount,rate,years,rate_shock,time_shock,discount=False):
    a,r,t=inputs(amount,rate,years)
    dr=number(rate_shock,"rate shock")
    dt=number(time_shock,"time shock")
    if t+dt<0:
        raise ValueError("shocked maturity must be nonnegative")
    sign=-1 if discount else 1
    base=valuation(a,r,t,discount)
    shocked=valuation(a,r+dr,t+dt,discount)
    from fractions import Fraction as F
    first=sign*(F(t)*F(dr)+F(r)*F(dt))
    cross=sign*F(dr)*F(dt)
    shift=first+cross
    correction=first*first/2+cross
    try:
        linear=float(F(base)*first)
        quadratic=float(F(base)*correction)
        second=float(F(base)*(first+correction))
    except OverflowError as exc:
        raise ValueError("Taylor change overflow") from exc
    if abs(shift)<2.0**-1022:
        # The quadratic term breaks midpoint ties even below float range.
        exact=float(F(base)*(shift+shift*shift/2))
    elif abs(shift)<=1:
        exact=number(base*math.expm1(float(shift)),"exact change")
    else:
        exact=number(shocked-base,"exact change")
    first_error=linear-exact
    error=second-exact
    if abs(shift)<=1:
        # Subtract the exponential series symbolically through degree two.
        remainder=(first*first-shift*shift)/2
        term=shift*shift/2
        for degree in range(3,25):
            term=term*shift/degree
            remainder-=term
        try:
            error=float(F(base)*remainder)
            first_error=float(F(base)*(remainder-first*first/2+first-shift))
        except OverflowError as exc:
            raise ValueError("Taylor error overflow") from exc
    return {"base":base,"shocked":shocked,
            "first_order_change":linear,
            "quadratic_correction":quadratic,
            "second_order_change":second,
            "exact_change":exact,
            "first_order_error":number(first_error,"first order error"),
            "second_order_error":number(error,"second order error")}

def polynomial(x,y):
    x=number(x,"x")
    y=number(y,"y")
    return number(x*x+3*x*y+2*y*y,"polynomial")

def assessment():
    return {
        "polynomial_base":polynomial(1,2),
        "polynomial_first_order_change":-1.4,
        "polynomial_second_order_change":-1.37,
        "polynomial_exact_change":number(polynomial(1.1,1.8)-polynomial(1,2),
                                         "polynomial change"),
        "future_value":taylor_changes(1000,0.05,2,0.01,0.5),
        "present_value":taylor_changes(1000,0.05,2,0.01,0.5,discount=True),
        "runtime_certified":False,
        "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
