"""Book 02 Section 18.7: numerical differentiation and integration lab."""
import json
import math
from fractions import Fraction

from collections.abc import Callable
from typing import TypedDict
from section_18_01 import present_value

Function = Callable[[float], float]


class Assessment(TypedDict):
    price: float
    forward_derivative: float
    central_derivative: float
    second_derivative: float
    analytic_duration: float
    numerical_duration: float
    analytic_convexity: float
    numerical_convexity: float
    trapezoid_20: float
    trapezoid_40: float
    simpson_20: float
    simpson_40: float
    analytic_continuous_pv: float
    step_study: list[dict[str, float]]
    refinement: dict[str, float]
    conventions: dict[str, str]
    runtime_certified: bool
    independent_review_completed: bool


def finite(value: object, name: str) -> float:
    if not isinstance(value,(float,int)) or type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def step(value: float) -> float:
    h=finite(value,"step")
    if h<=0:
        raise ValueError("step must be positive")
    return h

def _difference_points(x: float,h: float,two_sided: bool) -> tuple[float,float,float,float]:
    x,h=finite(x,"x"),step(h)
    plus=finite(x+h,"x+h")
    minus=finite(x-h,"x-h") if two_sided else x
    if plus==x or (two_sided and minus==x):
        raise ValueError("step too small to change x")
    return x,h,plus,minus

def _difference_result(exact: Fraction,name: str) -> float:
    try:
        result=float(exact)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if exact and result==0:
        raise ValueError(f"nonzero {name} underflows floating-point range")
    return finite(result,name)

def forward_difference(f: Function,x: float,h: float) -> float:
    x,h,plus,_=_difference_points(x,h,False)
    yp=Fraction(finite(f(plus),"f(x+h)"))
    y0=Fraction(finite(f(x),"f(x)"))
    return _difference_result((yp-y0)/(Fraction(plus)-Fraction(x)),"derivative")

def central_difference(f: Function,x: float,h: float) -> float:
    x,h,plus,minus=_difference_points(x,h,True)
    yp=Fraction(finite(f(plus),"f(x+h)"))
    ym=Fraction(finite(f(minus),"f(x-h)"))
    left=Fraction(x)-Fraction(minus)
    right=Fraction(plus)-Fraction(x)
    if left==right:
        return _difference_result((yp-ym)/(left+right),"derivative")
    # Differentiate the quadratic through the actual three samples.
    y0=Fraction(finite(f(x),"f(x)"))
    slope=(left*(yp-y0)/right + right*(y0-ym)/left)/(left+right)
    return _difference_result(slope,"derivative")

def second_difference(f: Function,x: float,h: float) -> float:
    x,h,plus,minus=_difference_points(x,h,True)
    yp=Fraction(finite(f(plus),"f(x+h)"))
    y0=Fraction(finite(f(x),"f(x)"))
    ym=Fraction(finite(f(minus),"f(x-h)"))
    left=Fraction(x)-Fraction(minus)
    right=Fraction(plus)-Fraction(x)
    curvature=2*((yp-y0)/right-(y0-ym)/left)/(left+right)
    return _difference_result(curvature,"second derivative")

def zero_price(rate: float, face: float=1000, years: float=2) -> float:
    r,f,t=finite(rate,"rate"),finite(face,"face"),finite(years,"years")
    if r<=-1 or f<=0 or t<=0:
        raise ValueError("invalid bond inputs")
    return present_value(f,r,t)

def quadrature_inputs(a: float,b: float,n: int,simpson: bool=False) -> tuple[float,float]:
    lo,hi=finite(a,"lower"),finite(b,"upper")
    if hi<=lo or type(n) is not int or n<1 or (simpson and n%2):
        raise ValueError("invalid quadrature bounds or panel count")
    return lo,hi

def trapezoid(f: Function,a: float,b: float,n: int) -> float:
    grid,h=_quadrature_grid(a,b,n)
    total=(Fraction(finite(f(grid[0]),"f(lower)"))+
           Fraction(finite(f(grid[-1]),"f(upper)")))/2
    for x in grid[1:-1]:
        total+=Fraction(finite(f(x),"integrand"))
    return _difference_result(h*total,"integral")

def _quadrature_grid(a: float,b: float,n: int,simpson: bool=False) -> tuple[list[float],Fraction]:
    lo,hi=quadrature_inputs(a,b,n,simpson)
    lower=Fraction(lo);h=(Fraction(hi)-lower)/n
    grid=[float(lower+i*h) for i in range(n+1)]
    if any(x>=y for x,y in zip(grid,grid[1:])):
        raise ValueError("quadrature grid collapses in floating-point representation")
    return grid,h

def simpson(f: Function,a: float,b: float,n: int) -> float:
    grid,h=_quadrature_grid(a,b,n,True)
    total=Fraction(finite(f(grid[0]),"f(lower)"))+Fraction(finite(f(grid[-1]),"f(upper)"))
    for i,x in enumerate(grid[1:-1],1):
        total+=(4 if i%2 else 2)*Fraction(finite(f(x),"integrand"))
    return _difference_result(h*total/3,"integral")

def continuous_cashflow_pv(cashflow_rate: float,discount_rate: float,years: float) -> float:
    c,r,t=finite(cashflow_rate,"cashflow_rate"),finite(discount_rate,"discount_rate"),finite(years,"years")
    if c<0 or t<0:
        raise ValueError("cashflow rate and maturity must be nonnegative")
    if c==0 or t==0:
        return 0.0
    if r==0:
        return _difference_result(Fraction(c)*Fraction(t),"PV")
    exponent=-Fraction(r)*Fraction(t)
    if abs(exponent)<=Fraction(1,2**26):
        # exprel(x)=(exp(x)-1)/x. On this interval the omitted relative
        # term is bounded by exp(abs(x))*abs(x)^4/120 (< 5e-34).
        factor=1+exponent/2+exponent**2/6+exponent**3/24
        return _difference_result(Fraction(c)*Fraction(t)*factor,"PV")
    try:
        x=float(exponent)
    except OverflowError:
        x=-math.inf if exponent<0 else math.inf
    try:
        growth=math.expm1(x)
    except OverflowError:
        growth=math.inf
    if math.isfinite(growth):
        return _difference_result(-Fraction(c)*Fraction(growth)/Fraction(r),"PV")
    # For positive growth too large for expm1, scale in the log domain.
    # This branch has ordinary math-library rounding, not an exact contract.
    log_value=math.log(c)-math.log(-r)+x+math.log1p(-math.exp(-x))
    try:
        result=math.exp(log_value)
    except OverflowError as exc:
        raise ValueError("PV outside floating-point range") from exc
    if result==0:
        raise ValueError("nonzero PV underflows floating-point range")
    return finite(result,"PV")

def assessment() -> Assessment:
    r=0.05
    p=zero_price(r)
    h=1e-4
    f=zero_price
    analytic_duration=2/(1+r)
    analytic_convexity=6/(1+r)**2
    rho=0.03
    g: Function=lambda t:100*math.exp(-rho*t)
    exact=continuous_cashflow_pv(100,rho,5)
    study=[]
    for delta in (2*h,h,h/2):
        study.append({"step":delta,"forward":forward_difference(f,r,delta),
                      "central":central_difference(f,r,delta),
                      "second":second_difference(f,r,delta)})
    mid=study[1]
    t20,t40=trapezoid(g,0,5,20),trapezoid(g,0,5,40)
    s20,s40=simpson(g,0,5,20),simpson(g,0,5,40)
    return {"price":p,"forward_derivative":mid["forward"],
            "central_derivative":mid["central"],"second_derivative":mid["second"],
            "analytic_duration":analytic_duration,"numerical_duration":-mid["central"]/p,
            "analytic_convexity":analytic_convexity,"numerical_convexity":mid["second"]/p,
            "trapezoid_20":t20,"trapezoid_40":t40,"simpson_20":s20,"simpson_40":s40,
            "analytic_continuous_pv":exact,"step_study":study,
            "conventions":{"bond":"annual effective yield, decimal",
                           "stream":"100 currency units per year, continuous rate 0.03, five years"},
            "refinement":{"trapezoid_estimate":abs(t40-t20)/3,
                          "trapezoid_absolute_error":abs(t40-exact),
                          "simpson_estimate":abs(s40-s20)/15,
                          "simpson_absolute_error":abs(s40-exact)},
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
