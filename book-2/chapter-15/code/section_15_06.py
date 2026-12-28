"""Book 02 Section 15.6: Hessians and mixed partials."""
import json
import math
from section_15_04 import covariance as checked_covariance
from decimal import Context, Decimal, localcontext
from fractions import Fraction as F
from typing import TypedDict

Pair = tuple[float, float]
Matrix = tuple[Pair, Pair]


def number(value: object, name: str) -> float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def polynomial(x: float, y: float) -> float:
    x=number(x,"x")
    y=number(y,"y")
    return number(x*x+3*x*y+2*y*y,"polynomial")

def polynomial_gradient(x: float, y: float) -> Pair:
    x=number(x,"x")
    y=number(y,"y")
    return (number(2*x+3*y,"gradient"),number(3*x+4*y,"gradient"))

def polynomial_hessian() -> Matrix:
    return ((2.0,3.0),(3.0,4.0))

def _amount(principal: float, rate: float, years: float) -> tuple[Decimal, F, F]:
    p = number(principal, "principal")
    r, t = F(number(rate, "rate")), F(number(years, "years"))
    if p < 0 or t < 0:
        raise ValueError("principal and years must be nonnegative")
    z = r*t
    # Even five maximum binary64 factors cannot offset this decay.
    if not p or z < -4500:
        return Decimal(0), r, t
    if z > 1500:
        raise ValueError("future value overflow")
    with localcontext(Context(prec=100)):
        exponent = Decimal(z.numerator)/Decimal(z.denominator)
        amount = Decimal(p)*exponent.exp()
        number(float(amount), "future value")
        return amount, r, t


def _scaled(amount: Decimal, factor: F) -> float:
    with localcontext(Context(prec=100)):
        result = amount*Decimal(factor.numerator)/Decimal(factor.denominator)
        return number(float(result), "scaled valuation")


def value(principal: float, rate: float, years: float) -> float:
    return float(_amount(principal, rate, years)[0])


def rate_time_gradient(principal: float, rate: float, years: float) -> Pair:
    amount, r, t = _amount(principal, rate, years)
    return _scaled(amount, t), _scaled(amount, r)


def rate_time_hessian(principal: float, rate: float, years: float) -> Matrix:
    amount, r, t = _amount(principal, rate, years)
    cross = _scaled(amount, 1+r*t)
    return ((_scaled(amount, t*t), cross), (cross, _scaled(amount, r*r)))


def second_order_change(principal: float, rate: float, years: float,
                        d_rate: float, d_years: float) -> dict[str, float]:
    amount, r, t = _amount(principal, rate, years)
    dr, dt = F(number(d_rate,"rate shock")), F(number(d_years,"time shock"))
    # Contract the Hessian before rounding. This retains small residuals.
    linear = t*dr + r*dt
    quadratic = linear*linear/2 + dr*dt
    return {"linear": _scaled(amount, linear),
            "quadratic": _scaled(amount, quadratic),
            "second_order": _scaled(amount, linear+quadratic)}


def exact_change(principal: float, rate: float, years: float,
                 d_rate: float, d_years: float) -> float:
    r=number(rate,"rate")
    t=number(years,"years")
    dr=number(d_rate,"rate shock")
    dt=number(d_years,"time shock")
    shocked=value(principal,r+dr,t+dt)
    base=value(principal,r,t)
    shift=F(t)*F(dr)+F(r)*F(dt)+F(dr)*F(dt)
    if abs(shift)<2.0**-1022:
        # The nonlinear remainder is negligible; scale before conversion.
        return number(float(F(base)*shift),"exact change")
    if abs(shift)<=1:
        return number(base*math.expm1(float(shift)),"exact change")
    return number(shocked-base,"exact change")

def portfolio_hessian(covariance: object) -> Matrix:
    (a, b), (_, c) = checked_covariance(covariance)
    cross = number(2*b, "Hessian entry")
    return ((number(2*a, "Hessian entry"), cross),
            (cross, number(2*c, "Hessian entry")))


class Assessment(TypedDict):
    polynomial_value: float
    polynomial_gradient: Pair
    polynomial_hessian: Matrix
    polynomial_hessian_determinant: float
    polynomial_exact_change: float
    future_value: float
    rate_time_gradient: Pair
    rate_time_hessian: Matrix
    first_order_change: float
    quadratic_correction: float
    second_order_change: float
    exact_change: float
    portfolio_hessian: Matrix
    runtime_certified: bool
    independent_review_completed: bool


def assessment() -> Assessment:
    p,r,t=1000.0,0.05,2.0
    dr,dt=0.01,0.5
    (xx, xy), (yx, yy) = polynomial_hessian()
    a=second_order_change(p,r,t,dr,dt)
    exact=exact_change(p,r,t,dr,dt)
    return {
        "polynomial_value":polynomial(1,2),
        "polynomial_gradient":polynomial_gradient(1,2),
        "polynomial_hessian":polynomial_hessian(),
        "polynomial_hessian_determinant":xx*yy-xy*yx,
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
