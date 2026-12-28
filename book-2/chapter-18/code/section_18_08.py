"""Book 02 Section 18.8: stopping rules and diagnostics lab."""
import json
import math
from collections.abc import Callable
from fractions import Fraction
from typing import TypedDict

from section_18_03 import (Pair, bisection, finite as finite, opposite_signs as opposite,
                           zero_coupon_residual as zero_coupon_residual)


class Row(TypedDict):
    iteration: int
    lower: float
    upper: float
    lower_residual: float
    upper_residual: float
    midpoint: float
    width: float
    residual: float


class Report(TypedDict):
    root: float
    bracket: Pair
    initial_bracket: Pair
    initial_values: Pair
    width: float
    error_bound: float
    residual: float
    absolute_residual: float
    residual_tol: float | None
    residual_met: bool | None
    status: str
    iterations: int
    evaluations: int
    atol: float
    rtol: float
    max_iter: int
    trace: list[Row]
    bracket_endpoint_residuals: Pair
    bracket_invariant: bool


class Assessment(TypedDict):
    result: Report
    analytic_yield: float
    absolute_yield_difference: float
    conventions: dict[str, str]
    runtime_certified: bool
    independent_review_completed: bool


def audited_bisection(function: Callable[[float],float], lower: float, upper: float,
                      atol: float=1e-10, rtol: float=1e-10, max_iter: int=100,
                      *, residual_tol: float | None=None) -> Report:
    """Replay the solver's bracket decisions without repeating any evaluations."""
    if residual_tol is not None:
        residual_tol=finite(residual_tol,"residual_tol")
        if residual_tol<0:
            raise ValueError("residual tolerance must be nonnegative")
    run=bisection(function,lower,upper,atol,rtol,max_iter)
    initial=(float(lower),float(upper))
    a,b=initial
    fa,fb=run["initial_values"]
    trace: list[Row]=[]
    valid=True
    for i,step in enumerate(run["trace"]):
        m,fm=step["midpoint"],step["residual"]
        valid=valid and (step["bracket"]==(a,b) and step["endpoint_values"]==(fa,fb)
                         and opposite(fa,fb) and a<m<b
                         and m==float((Fraction(a)+Fraction(b))/2))
        trace.append({"iteration":i,"lower":a,"upper":b,"lower_residual":fa,
                      "upper_residual":fb,"midpoint":m,"width":step["width"],"residual":fm})
        if i<run["iterations"]:
            if opposite(fa,fm):
                b,fb=m,fm
            else:
                a,fa=m,fm

    root,residual=run["root"],run["residual"]
    if residual==0:
        valid=valid and ((root==a and fa==0) or (root==b and fb==0) or
                         bool(trace and trace[-1]["midpoint"]==root and trace[-1]["residual"]==0))
        a=b=root
        fa=fb=0.
    else:
        valid=valid and opposite(fa,fb) and a<=root<=b
    return {"root":root,"bracket":run["bracket"],"initial_bracket":initial,
            "initial_values":run["initial_values"],"width":run["width"],
            "error_bound":run["error_bound"],"residual":residual,
            "absolute_residual":abs(residual),"residual_tol":residual_tol,
            "residual_met":None if residual_tol is None else abs(residual)<=residual_tol,
            "status":run["status"],"iterations":run["iterations"],
            "evaluations":run["evaluations"],"atol":run["atol"],"rtol":run["rtol"],
            "max_iter":max_iter,"trace":trace,"bracket_endpoint_residuals":(fa,fb),
            "bracket_invariant":valid and (a,b)==run["bracket"]}


def assessment() -> Assessment:
    result=audited_bisection(zero_coupon_residual,0,0.2,residual_tol=1e-8)
    reference=math.sqrt(1000/900)-1
    return {"result":result,"analytic_yield":reference,
            "absolute_yield_difference":abs(result["root"]-reference),
            "conventions":{"yield":"annual effective rate in decimal units, above -1",
                           "residual":"discounted face value minus price in currency units",
                           "cash_flow":"1000 in two years, price 900",
                           "residual_policy":"diagnostic only"},
            "runtime_certified":False,"independent_review_completed":False}


if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
