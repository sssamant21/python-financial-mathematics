"""Book 02 Section 15.6: Hessians and mixed partials."""
import json
import math
from section_15_04 import covariance as checked_covariance

def number(value,name):
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def polynomial(x,y):
    x=number(x,"x")
    y=number(y,"y")
    return number(x*x+3*x*y+2*y*y,"polynomial")

def polynomial_gradient(x,y):
    x=number(x,"x")
    y=number(y,"y")
    return (number(2*x+3*y,"gradient"),number(3*x+4*y,"gradient"))

def polynomial_hessian():
    return ((2.0,3.0),(3.0,4.0))

def value(principal,rate,years):
    p=number(principal,"principal")
    r=number(rate,"rate")
    t=number(years,"years")
    if p<0 or t<0:
        raise ValueError("principal and years must be nonnegative")
    try:
        if r*t < -1500:
            return 0.0  # Even maximum finite principal cannot lift this above half an ulp of zero.
        if p==0:
            return 0.0
        if r*t > 1500:  # Even the smallest positive binary64 principal overflows.
            raise ValueError("future value overflow")
        if abs(r*t) > 700 or (r*t > 0 and math.log(p)+r*t > 709):
            from decimal import Decimal, localcontext
            with localcontext() as ctx:
                ctx.prec=100
                return number(float(Decimal(p)*(Decimal(r)*Decimal(t)).exp()),"future value")
        return number(p*math.exp(r*t),"future value")
    except OverflowError as exc:
        raise ValueError("future value overflow") from exc

def rate_time_gradient(principal,rate,years):
    r=number(rate,"rate")
    t=number(years,"years")
    v=value(principal,r,t)
    if r*t < -3000:
        return (0.,-0.)
    if r*t < -700 or v < 2.0**-1022:
        from decimal import Decimal, localcontext
        with localcontext() as ctx:
            ctx.prec=100
            rate,time=Decimal(r),Decimal(t)
            amount=Decimal(principal)*(rate*time).exp()
            return (number(float(time*amount),"rate derivative"),
                    number(float(rate*amount),"time derivative"))
    return (number(t*v,"rate derivative"),number(r*v,"time derivative"))

def rate_time_hessian(principal,rate,years):
    r=number(rate,"rate")
    t=number(years,"years")
    v=value(principal,r,t)
    if r*t < -3000:
        # Even the largest principal and two finite factors cannot survive.
        return ((0.,-0.),(-0.,0.))
    if r*t < -700 or v < 2.0**-1022:
        from decimal import Decimal, localcontext
        with localcontext() as ctx:
            ctx.prec=100
            rate,time=Decimal(r),Decimal(t)
            z=rate*time
            amount=Decimal(principal)*z.exp()
            cross=number(float(amount*(1+z)),"mixed derivative")
            return ((number(float(amount*time*time),"rate curvature"),cross),
                    (cross,number(float(amount*rate*rate),"time curvature")))
    from fractions import Fraction
    # Preserve the sign when the rounded product is exactly -1.
    factor=float(1+Fraction(r)*Fraction(t)) if -2 < r*t < 0 else 1+r*t
    mixed=number(v*factor,"mixed derivative")
    return ((number(t*v*t,"rate curvature"),mixed),
            (mixed,number(r*v*r,"time curvature")))

def second_order_change(principal,rate,years,d_rate,d_years):
    dr=number(d_rate,"rate shock")
    dt=number(d_years,"time shock")
    gradient=rate_time_gradient(principal,rate,years)
    h=rate_time_hessian(principal,rate,years)
    linear=number(gradient[0]*dr+gradient[1]*dt,"linear change")
    quadratic=number(0.5*h[0][0]*dr*dr+h[0][1]*dr*dt+
                     0.5*h[1][1]*dt*dt,"quadratic correction")
    # Sum the Taylor coefficients before rounding when terms oppose.
    total=linear+quadratic
    if linear and quadratic and (linear<0)!=(quadratic<0):
        from fractions import Fraction as F
        shift=F(float(years))*F(dr)+F(float(rate))*F(dt)
        coefficient=shift+shift*shift/2+F(dr)*F(dt)
        try:
            total=float(F(value(principal,rate,years))*coefficient)
        except OverflowError as exc:
            raise ValueError("second order change overflow") from exc
    return {"linear":linear,"quadratic":quadratic,
            "second_order":number(total,"second order change")}

def exact_change(principal,rate,years,d_rate,d_years):
    r=number(rate,"rate")
    t=number(years,"years")
    dr=number(d_rate,"rate shock")
    dt=number(d_years,"time shock")
    shocked=value(principal,r+dr,t+dt)
    base=value(principal,r,t)
    from fractions import Fraction as F
    shift=F(t)*F(dr)+F(r)*F(dt)+F(dr)*F(dt)
    if abs(shift)<2.0**-1022:
        # The nonlinear remainder is negligible; scale before conversion.
        return number(float(F(base)*shift),"exact change")
    if abs(shift)<=1:
        return number(base*math.expm1(float(shift)),"exact change")
    return number(shocked-base,"exact change")

def portfolio_hessian(covariance):
    rows=checked_covariance(covariance)
    return tuple(tuple(number(2*v,"Hessian entry") for v in row) for row in rows)

def assessment():
    p,r,t=1000.0,0.05,2.0
    dr,dt=0.01,0.5
    a=second_order_change(p,r,t,dr,dt)
    exact=exact_change(p,r,t,dr,dt)
    return {
        "polynomial_value":polynomial(1,2),
        "polynomial_gradient":polynomial_gradient(1,2),
        "polynomial_hessian":polynomial_hessian(),
        "polynomial_hessian_determinant":-1.0,
        "polynomial_exact_change":polynomial(1.1,1.8)-polynomial(1,2),
        "future_value":value(p,r,t),
        "rate_time_gradient":rate_time_gradient(p,r,t),
        "rate_time_hessian":rate_time_hessian(p,r,t),
        "first_order_change":a["linear"],
        "quadratic_correction":a["quadratic"],
        "second_order_change":a["second_order"],
        "exact_change":exact,
        "portfolio_hessian":portfolio_hessian(((0.04,0.01),(0.01,0.09))),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
