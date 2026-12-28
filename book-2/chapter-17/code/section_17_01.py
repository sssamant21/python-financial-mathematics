"""Book 02 Section 17.1: feasible sets and portfolio constraints."""
import json
import math
from fractions import Fraction
from typing import TypedDict

class Report(TypedDict):
    weights: list[float]
    caps: list[float]
    tolerance: float
    equality_residual: float
    inequality_residuals: dict[str, float]
    maximum_inequality_violation: float
    feasible: bool
    exactly_feasible: bool
    active_inequalities: list[str]
    near_binding: list[str]
    variance: float

class Solution(TypedDict):
    w1: float
    w2: float
    variance: float
    feasibility: Report

class Assessment(TypedDict):
    full_investment: Solution
    capped: Solution
    example: Report
    infeasible_example: Report
    zero_weights: Report
    interior: Report
    short_position: Report
    contradictory_caps: bool
    runtime_certified: bool
    independent_review_completed: bool


def finite(x: object, name: str) -> float:
    if type(x) is not int and type(x) is not float:
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        value=float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value

def rounded(value: Fraction) -> float:
    try:
        return float(value)
    except OverflowError as exc:
        raise ValueError("result outside floating-point range") from exc

def variance(w1: float, w2: float) -> float:
    x, y = Fraction(finite(w1,"w1")), Fraction(finite(w2,"w2"))
    return rounded((4*x*x + 2*x*y + 9*y*y)/100)

def feasibility(w1: float, w2: float, cap1: float = 1.0, cap2: float = 1.0,
                tolerance: float = 1e-10) -> Report:
    a,b=finite(w1,"w1"),finite(w2,"w2")
    u,v=finite(cap1,"cap1"),finite(cap2,"cap2")
    tol=finite(tolerance,"tolerance")
    if not 0<=u<=1 or not 0<=v<=1 or tol<0:
        raise ValueError("caps must be in [0,1] and tolerance nonnegative")
    x, y, eps = Fraction(a), Fraction(b), Fraction(tol)
    equality = x+y-1
    gaps = {"w1_lower": -x, "w2_lower": -y,
            "w1_cap": x-Fraction(u), "w2_cap": y-Fraction(v)}
    violation = max(Fraction(), *gaps.values())
    exact = equality == 0 and violation == 0
    return {"weights":[a,b], "caps":[u,v], "tolerance":tol,
            "equality_residual":rounded(equality),
            "inequality_residuals":{k:rounded(g) for k,g in gaps.items()},
            "maximum_inequality_violation":rounded(violation),
            "feasible":abs(equality)<=eps and violation<=eps,
            "exactly_feasible":exact,
            "active_inequalities":[k for k,g in gaps.items() if exact and g==0],
            "near_binding":[k for k,g in gaps.items() if abs(g)<=eps],
            "variance":variance(a,b)}

def minimum_variance_full_investment(cap1: float = 1.0, cap2: float = 1.0) -> Solution:
    u,v=finite(cap1,"cap1"),finite(cap2,"cap2")
    if not 0<=u<=1 or not 0<=v<=1:
        raise ValueError("caps must be in [0,1]")
    if Fraction(u)+Fraction(v)<1:
        raise ValueError("infeasible full-investment caps")
    # At least one weight is >= 1/2, so exact binary64 complements
    # both lie on the 2^-53 grid. Round caps inward on that grid.
    scale=2**53
    lower=scale-int(v*scale)
    upper=int(u*scale)
    nearest=(8*scale+5)//11
    a=min(upper,max(lower,nearest))/scale
    return {"w1":a,"w2":1-a,"variance":variance(a,1-a),
            "feasibility":feasibility(a,1-a,u,v)}

def assessment() -> Assessment:
    return {"full_investment":minimum_variance_full_investment(),
            "capped":minimum_variance_full_investment(0.6,1),
            "zero_weights":feasibility(0,0),
            "interior":feasibility(0.5,0.5),
            "short_position":feasibility(-0.1,1.1),
            "contradictory_caps":2*Fraction(0.4)<1,
            "example":feasibility(0.6,0.4,0.6,1),
            "infeasible_example":feasibility(0.8,0.2,0.6,1),
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
