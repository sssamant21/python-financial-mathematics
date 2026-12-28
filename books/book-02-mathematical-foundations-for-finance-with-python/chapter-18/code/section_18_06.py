"""Book 02 Section 18.6: interpolation and extrapolation lab."""
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict
from section_18_01 import present_value

Vector = tuple[float, ...]


class Financial(TypedDict):
    rate_midpoint: float
    discount_from_rate: float
    discount_linear: float
    discount_log_linear: float
    discount_endpoints: tuple[float, float]


class Assessment(TypedDict):
    financial: Financial
    quadratic_interpolated: float
    linear_midpoint: float
    extrapolated_rate: float
    extrapolation_policy: str
    curvature_example: dict[str, float]
    runtime_certified: bool
    independent_review_completed: bool


def finite(value: object, name: str) -> float:
    if not isinstance(value,(int,float)) or type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x

def nodes(xs: Sequence[float], ys: Sequence[float]) -> tuple[Vector,Vector]:
    if not isinstance(xs,(tuple,list)) or not isinstance(ys,(tuple,list)):
        raise TypeError("nodes must be lists or tuples")
    if len(xs)!=len(ys) or len(xs)<2:
        raise ValueError("at least two paired knots required")
    x=tuple(finite(v,"x") for v in xs)
    y=tuple(finite(v,"y") for v in ys)
    if any(a>=b for a,b in zip(x,x[1:])):
        raise ValueError("knots must be strictly increasing")
    return x,y

def _rounded_interpolant(exact: Fraction) -> float:
    try:
        result=float(exact)
    except OverflowError as exc:
        raise ValueError("interpolated result outside floating-point range") from exc
    if exact and result==0:
        raise ValueError("nonzero interpolated result underflows floating-point range")
    return finite(result,"interpolated result")

def linear_segment(x0: float,y0: float,x1: float,y1: float,query: float) -> float:
    a,u,b,v,q=(finite(value,"linear input") for value in (x0,y0,x1,y1,query))
    if a>=b:
        raise ValueError("knots must increase")
    exact=Fraction(u)+(Fraction(q)-Fraction(a))*(Fraction(v)-Fraction(u))/(Fraction(b)-Fraction(a))
    return _rounded_interpolant(exact)

def _query(xs: Vector, query: float, allow_extrapolation: bool) -> float:
    if type(allow_extrapolation) is not bool:
        raise TypeError("allow_extrapolation must be a boolean")
    q=finite(query,"query")
    if not allow_extrapolation and not xs[0]<=q<=xs[-1]:
        raise ValueError("extrapolation disabled")
    return q


def piecewise_linear(xs: Sequence[float], ys: Sequence[float], query: float,
                     allow_extrapolation: bool=False) -> float:
    x,y=nodes(xs,ys)
    q=_query(x,query,allow_extrapolation)
    if q<=x[0]:
        i=0
    elif q>=x[-1]:
        i=len(x)-2
    else:
        i=next(j for j in range(len(x)-1) if x[j]<=q<=x[j+1])
    return linear_segment(x[i],y[i],x[i+1],y[i+1],q)

def lagrange(xs: Sequence[float], ys: Sequence[float], query: float,
             allow_extrapolation: bool=False) -> float:
    knots,y=nodes(xs,ys)
    q=Fraction(_query(knots,query,allow_extrapolation))
    x=tuple(Fraction(xi) for xi in knots)
    total=Fraction(0)
    for i,yi in enumerate(y):
        basis=Fraction(1)
        for j,xj in enumerate(x):
            if i!=j:
                basis*=(q-xj)/(x[i]-xj)
        total+=Fraction(yi)*basis
    return _rounded_interpolant(total)

def discount_factor(rate: float, years: float) -> float:
    """A discount factor is the present value of a single unit."""
    return present_value(1.0,rate,years)


def financial_comparison() -> Financial:
    t=(1.0,3.0)
    rates=(0.04,0.05)
    d1=discount_factor(rates[0],t[0])
    d3=discount_factor(rates[1],t[1])
    rate_mid=piecewise_linear(t,rates,2.0)
    d_rate=discount_factor(rate_mid,2.0)
    d_linear=piecewise_linear(t,(d1,d3),2.0)
    d_log=math.exp(piecewise_linear(t,(math.log(d1),math.log(d3)),2.0))
    return {"rate_midpoint":rate_mid,"discount_from_rate":d_rate,
            "discount_linear":d_linear,"discount_log_linear":d_log,
            "discount_endpoints":(d1,d3)}

def assessment() -> Assessment:
    # For f(x)=1+x^2 on [1,2], the curvature bound is attained at 1.5.
    linear=piecewise_linear((1,2),(2,5),1.5)
    truth=1+1.5**2
    return {"financial":financial_comparison(),
            "curvature_example":{"linear":linear,"truth":truth,
                                 "absolute_error":abs(linear-truth),
                                 "bound":2*(2-1)**2/8},
            "extrapolation_policy":"Explicit True extends the nearest linear segment or the full polynomial",
            "quadratic_interpolated":lagrange((0,1,2),(1,2,5),1.5),
            "linear_midpoint":piecewise_linear((1,3),(0.04,0.05),2),
            "extrapolated_rate":piecewise_linear((1,3),(0.04,0.05),4,True),
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
