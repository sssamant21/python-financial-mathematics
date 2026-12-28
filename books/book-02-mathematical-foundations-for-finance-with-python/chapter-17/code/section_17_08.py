"""Book 02 Section 17.8: independent two-asset KKT certificate."""
import json
import math

from collections.abc import Sequence
from fractions import Fraction
from typing import TypedDict

Pair = tuple[float, float]

class Report(TypedDict):
    weights: Pair
    cap: float
    equality_multiplier: float
    inequality_multipliers: tuple[float, ...]
    tolerances: dict[str, float]
    objective: float
    gradient: Pair
    equality_residual: float
    inequality_residuals: tuple[float, ...]
    stationarity: Pair
    complementarity: tuple[float, ...]
    primal_violation: float
    dual_violation: float
    stationarity_norm: float
    complementarity_norm: float
    convex_hessian_certified: bool
    dual_bound_exact: str | None
    duality_gap: float | None
    passes: bool

class Assessment(TypedDict):
    valid: Report
    cap_violation: Report
    nonstationary: Report
    runtime_certified: bool
    independent_review_completed: bool

def display(q: Fraction) -> float:
    try:
        v = float(q)
    except OverflowError as exc:
        raise ValueError("report field overflow") from exc
    if q and not v:
        raise ValueError("report field underflow")
    return v

def finite(value: object, name: str) -> float:
    if not isinstance(value,(float,int)) or type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        v=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

def verify(weights: Sequence[float], lam: float, multipliers: Sequence[float],
           cap: float = 0.6, tolerance: float = 1e-9, *,
           dual_tol: float | None = None, stationarity_tol: float | None = None,
           complementarity_tol: float | None = None) -> Report:
    if not isinstance(weights,(tuple,list)) or len(weights)!=2:
        raise ValueError("two weights required")
    if not isinstance(multipliers,(tuple,list)) or len(multipliers)!=3:
        raise ValueError("three multipliers required")
    x,y=(Fraction(finite(v,"weight")) for v in weights)
    lmb = Fraction(finite(lam,"lambda"))
    m = tuple(Fraction(finite(v,"multiplier")) for v in multipliers)
    u = Fraction(finite(cap,"cap"))
    tol = finite(tolerance,"tolerance")
    limits = {"primal":tol, "dual":tol if dual_tol is None else finite(dual_tol,"dual"),
              "stationarity":tol if stationarity_tol is None else finite(stationarity_tol,"stationarity"),
              "complementarity":tol if complementarity_tol is None else finite(complementarity_tol,"complementarity")}
    if min(limits.values()) < 0 or not 0 <= u <= 1:
        raise ValueError("invalid cap or tolerance")

    # Decimal model, exact represented candidate. Round only after comparisons.
    objective = (4*x*x+2*x*y+9*y*y)/100
    grad = ((4*x+y)/50,(x+9*y)/50)
    equality = x+y-1
    inequalities = (-x,-y,x-u)
    a,b = lmb-m[0]+m[2], lmb-m[1]
    stationarity = (grad[0]+a,grad[1]+b)
    products = tuple(v*g for v,g in zip(m,inequalities))
    primal = max(abs(equality),*inequalities)
    dual = max(Fraction(0),-min(m))
    stat = max(map(abs,stationarity))
    comp = max(map(abs,products))
    # 50 times the Hessian has leading minors 4 and 35.
    positive = 4 > 0 and 4*9-1 > 0
    passes = (positive and primal<=limits["primal"] and dual<=limits["dual"]
              and stat<=limits["stationarity"] and comp<=limits["complementarity"])

    # Minimize the Lagrangian over unrestricted weights by completing the square.
    bound = None if dual else -lmb-u*m[2]-Fraction(5,7)*(9*a*a-2*a*b+4*b*b)
    gap = None if primal or bound is None else display(objective-bound)
    return {"weights":(float(x),float(y)), "cap":float(u),
            "equality_multiplier":float(lmb), "inequality_multipliers":tuple(map(float,m)),
            "tolerances":limits, "objective":display(objective),
            "gradient":(display(grad[0]),display(grad[1])),
            "equality_residual":display(equality),
            "inequality_residuals":tuple(map(display,inequalities)),
            "stationarity":(display(stationarity[0]),display(stationarity[1])),
            "complementarity":tuple(map(display,products)),
            "primal_violation":display(primal), "dual_violation":display(dual),
            "stationarity_norm":display(stat), "complementarity_norm":display(comp),
            "dual_bound_exact":None if bound is None else str(bound),
            "duality_gap":gap, "convex_hessian_certified":positive, "passes":passes}

def assessment() -> Assessment:
    return {"valid":verify((0.6,0.4),-0.084,(0,0,0.028)),
            "cap_violation":verify((0.7,0.3),-0.084,(0,0,0.028)),
            "nonstationary":verify((0.5,0.5),0,(0,0,0)),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
