"""Book 02 Section 18.4: safeguarded Newton and bisection lab."""
import json
import math
from collections.abc import Callable
from fractions import Fraction
from typing import TypedDict

from section_18_03 import (finite as finite, opposite_signs as opposite,
                           npv_residual, upward, zero_coupon_residual)

Pair = tuple[float, float]


class Step(TypedDict):
    bracket: Pair
    endpoint_values: Pair
    iterate: float
    value: float
    derivative: float
    newton_candidate: float | None
    decision: str
    proposal: float
    residual: float
    retained: Pair


class Result(TypedDict):
    root: float
    bracket: Pair
    initial_bracket: Pair
    initial_values: Pair
    width: float
    error_bound: float
    residual: float
    iterations: int
    newton_steps: int
    bisection_steps: int
    status: str
    trace: list[Step]
    atol: float
    rtol: float
    max_iter: int


class Assessment(TypedDict):
    zero_coupon: Result
    zero_coupon_analytic: float
    npv: Result
    npv_analytic: float
    conventions: dict[str, str]
    runtime_certified: bool
    independent_review_completed: bool


def newton_step(x: float, fx: float, derivative: float) -> float | None:
    """Return a finite proposal or request fallback for zero slope or overflow."""
    x = finite(x, "iterate")
    fx = finite(fx, "value")
    slope = finite(derivative, "derivative")
    if not slope:
        return None
    candidate = x - fx/slope
    return candidate if math.isfinite(candidate) else None


def safeguarded_newton(f: Callable[[float], float], df: Callable[[float], float],
                       lower: float, upper: float, atol: float = 1e-12,
                       rtol: float = 1e-12, max_iter: int = 200) -> Result:
    a,b = finite(lower,"lower"),finite(upper,"upper")
    atol,rtol = finite(atol,"atol"),finite(rtol,"rtol")
    if not a<b or atol<=0 or rtol<0:
        raise ValueError("invalid bracket or tolerances")
    if type(max_iter) is not int or max_iter<1:
        raise ValueError("max_iter must be a positive integer")
    fa,fb = finite(f(a),"f(lower)"),finite(f(b),"f(upper)")
    initial,values = (a,b),(fa,fb)
    trace: list[Step] = []
    accepted = 0

    def finish(root: float, residual: float, status: str) -> Result:
        lo,hi = (root,root) if residual==0 else (a,b)
        radius = max(Fraction(root)-Fraction(lo),Fraction(hi)-Fraction(root))
        return {"root":root,"bracket":(lo,hi),"initial_bracket":initial,
                "initial_values":values,"width":upward(Fraction(hi)-Fraction(lo)),
                "error_bound":upward(radius),"residual":residual,
                "iterations":len(trace),"newton_steps":accepted,
                "bisection_steps":len(trace)-accepted,"status":status,
                "trace":trace,"atol":atol,"rtol":rtol,"max_iter":max_iter}

    if fa==0 or fb==0:
        return finish(a if fa==0 else b,0.0,"endpoint_root")
    if not opposite(fa,fb):
        raise ValueError("endpoints must have opposite signs")
    x = float((Fraction(a)+Fraction(b))/2)
    for k in range(max_iter+1):
        left,right = Fraction(a),Fraction(b)
        width = right-left
        mid = float((left+right)/2)
        narrow = width<=Fraction(atol)+Fraction(rtol)*max(abs(left),abs(right))
        if mid==a or mid==b:
            return finish(mid,fa if mid==a else fb,"converged" if narrow else "stagnation")
        if narrow or k==max_iter:
            fm = finite(f(mid),"f(mid)")
            if fm==0:
                return finish(mid,fm,"exact_root")
            return finish(mid,fm,"converged" if narrow else "max_iter")
        fx = finite(f(x),"f(iterate)")
        if fx==0:
            return finish(x,fx,"exact_root")
        slope = finite(df(x),"df(iterate)")
        candidate = newton_step(x,fx,slope)
        proposal = mid
        if candidate is None:
            decision = "zero_derivative" if slope==0 else "nonfinite_proposal"
        elif candidate==x:
            decision = "unchanged_proposal"
        elif left+width/4 < candidate < right-width/4:
            decision = "newton"
            proposal = candidate
            accepted += 1
        else:
            decision = "outside_middle_half"
        fp = finite(f(proposal),"f(proposal)")
        old,signs = (a,b),(fa,fb)
        if fp==0:
            a=b=proposal
        elif opposite(fa,fp):
            b,fb=proposal,fp
        else:
            a,fa=proposal,fp
        trace.append({"bracket":old,"endpoint_values":signs,"iterate":x,
                      "value":fx,"derivative":slope,"newton_candidate":candidate,
                      "decision":decision,"proposal":proposal,"residual":fp,
                      "retained":(a,b)})
        if fp==0:
            return finish(proposal,fp,"exact_root")
        x=proposal
    raise AssertionError("unreachable")


def zero_coupon(rate: float) -> float:
    return zero_coupon_residual(rate)


def _derivative(rate: float, scale: int, power: int) -> float:
    r=finite(rate,"rate")
    if r<=-1:
        raise ValueError("rate must exceed -1")
    result=float(-scale/(1+Fraction(r))**power)
    if result==0:
        raise ValueError("nonzero derivative underflow")
    return result


def zero_coupon_derivative(rate: float) -> float:
    return _derivative(rate,2000,3)


def npv(rate: float) -> float:
    return npv_residual(rate)


def npv_derivative(rate: float) -> float:
    return _derivative(rate,1100,2)


def assessment() -> Assessment:
    return {"zero_coupon":safeguarded_newton(zero_coupon,zero_coupon_derivative,0,0.2),
            "zero_coupon_analytic":math.sqrt(1000/900)-1,
            "npv":safeguarded_newton(npv,npv_derivative,0,0.2),
            "npv_analytic":0.1,
            "conventions":{"rate":"annual effective, decimal, above -1",
                           "residual":"currency units",
                           "zero_coupon":"1000 due in two years, price 900",
                           "zero_coupon_derivative":"-2000/(1+r)^3",
                           "npv":"1000 outlay and 1100 in one year",
                           "npv_derivative":"-1100/(1+r)^2"},
            "runtime_certified":False,"independent_review_completed":False}


if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
