"""Book 02 Section 18.3: bracketing and bisection reference lab."""
import json
import math

from collections.abc import Callable
from decimal import Context, Decimal, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow, localcontext
from fractions import Fraction
from typing import TypedDict

Pair = tuple[float, float]


class Step(TypedDict):
    bracket: Pair
    endpoint_values: Pair
    width: float
    midpoint: float
    residual: float


class Result(TypedDict):
    root: float
    bracket: Pair
    width: float
    error_bound: float
    residual: float
    iterations: int
    evaluations: int
    status: str
    trace: list[Step]
    initial_values: Pair
    atol: float
    rtol: float


class Assessment(TypedDict):
    yield_solution: Result
    yield_analytical: float
    yield_initial_signs: Pair
    npv_solution: Result
    npv_analytical: float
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

def opposite_signs(a: float,b: float) -> bool:
    return (a<0 and b>0) or (a>0 and b<0)

def upward(q: Fraction) -> float:
    value = float(q)
    if value < q:
        value = math.nextafter(value, math.inf)
    if not math.isfinite(value):
        raise OverflowError("bracket measurement exceeds float range")
    return value


def bisection(function: Callable[[float],float], lower: float, upper: float,
              atol: float=1e-12, rtol: float=1e-12, max_iter: int=200) -> Result:
    a,b=finite(lower,"lower"),finite(upper,"upper")
    atol,rtol=finite(atol,"atol"),finite(rtol,"rtol")
    if type(max_iter) is not int or max_iter<1:
        raise ValueError("max_iter must be a positive integer")
    if not a<b or atol<=0 or rtol<0:
        raise ValueError("invalid bracket or tolerances")
    fa,fb=finite(function(a),"f(lower)"),finite(function(b),"f(upper)")
    initial = fa,fb
    trace: list[Step] = []

    def finish(x: float, fx: float, status: str, count: int) -> Result:
        left,right = (x,x) if fx==0 else (a,b)
        radius = max(Fraction(x)-Fraction(left), Fraction(right)-Fraction(x))
        return {"root":x, "bracket":(left,right),
                "width":upward(Fraction(right)-Fraction(left)),
                "error_bound":upward(radius), "residual":fx,
                "iterations":count, "evaluations":2+len(trace),
                "status":status, "trace":trace, "initial_values":initial,
                "atol":atol, "rtol":rtol}

    if fa==0 or fb==0:
        return finish(a if fa==0 else b,0.,"endpoint_root",0)
    if not opposite_signs(fa,fb):
        raise ValueError("endpoints must have opposite function signs")
    for count in range(max_iter+1):
        left,right = Fraction(a),Fraction(b)
        width = right-left
        limit = Fraction(atol)+Fraction(rtol)*max(abs(left),abs(right))
        midpoint = float((left+right)/2)
        if midpoint==a or midpoint==b:
            status = "converged" if width<=limit else "stagnation"
            return finish(midpoint,fa if midpoint==a else fb,status,count)
        fm=finite(function(midpoint),"f(midpoint)")
        trace.append({"bracket":(a,b), "endpoint_values":(fa,fb),
                      "width":upward(width), "midpoint":midpoint, "residual":fm})
        if fm==0:
            return finish(midpoint,fm,"exact_root",count)
        if width<=limit:
            return finish(midpoint,fm,"converged",count)
        if count==max_iter:
            return finish(midpoint,fm,"max_iter",count)
        if opposite_signs(fa,fm):
            b,fb=midpoint,fm
        else:
            a,fa=midpoint,fm
    raise AssertionError("unreachable")


def zero_coupon_residual(rate: float, face: float=1000.0, price: float=900.0,
                         years: float=2.0) -> float:
    r=finite(rate,"rate")
    f,p,t=(finite(v,n) for v,n in
           ((face,"face"),(price,"price"),(years,"years")))
    if r<=-1 or f<=0 or p<=0 or t<=0:
        raise ValueError("invalid financial inputs")
    if r==0:
        return f-p
    exponent=-t*math.log1p(r)
    if exponent>2000:
        raise ValueError("residual overflow")
    if exponent < -2000:
        return -p
    # Subtract before converting the complete price discrepancy to binary64.
    try:
        delta: Fraction | Decimal
        if t.is_integer() and t<=100:
            delta=Fraction(f)/(1+Fraction(r))**int(t)-Fraction(p)
        else:
            with localcontext(Context(prec=850,rounding=ROUND_HALF_EVEN,
                              Emin=-999999,Emax=999999,capitals=1,clamp=0,
                              flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
                delta=Decimal(f)*(1+Decimal(r))**(-Decimal(t))-Decimal(p)
        result=float(delta)
    except OverflowError as exc:
        raise ValueError("residual overflow") from exc
    if not math.isfinite(result) or (delta and result==0):
        raise ValueError("residual outside floating-point range")
    return result


def npv_residual(rate: float) -> float:
    return zero_coupon_residual(rate,1100,1000,1)


def assessment() -> Assessment:
    yield_result=bisection(zero_coupon_residual,0,0.2)
    npv_result=bisection(npv_residual,0,0.2)
    return {"yield_solution":yield_result,
            "yield_analytical":math.sqrt(1000/900)-1,
            "yield_initial_signs":(zero_coupon_residual(0),
                                   zero_coupon_residual(0.2)),
            "npv_solution":npv_result,
            "npv_analytical":0.1,
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
