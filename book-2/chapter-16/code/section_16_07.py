"""Book 02 Section 16.7: scaling and deterministic local multistart."""
import json
import math
from fractions import Fraction

from typing import TypedDict
from section_16_01 import finite as finite

class Run(TypedDict):
    start: float
    x: float
    objective: float
    gradient: float
    curvature: float
    iterations: int
    status: str
    runtime_certified: bool

class Rejection(TypedDict):
    index: int
    start: float
    status: str

class Pool(TypedDict):
    rejected_starts: list[Rejection]
    runs: list[Run]
    best_observed: Run | None
    global_optimality_certified: bool

class Assessment(TypedDict):
    raw_loss: float
    scaled_loss: float
    scaled_parameters: tuple[float, float]
    round_trip: tuple[float, float]
    raw_condition_number: int
    scaled_condition_number: int
    multistart: Pool
    runtime_certified: bool
    independent_review_completed: bool

def _half_squared_norm(u: Fraction, v: Fraction) -> float:
    try:
        return float((u*u+v*v)/2)
    except OverflowError as exc:
        raise ValueError("quadratic objective outside floating-point range") from exc

def raw_quadratic(x: float, y: float) -> float:
    x,y=finite(x,"x"),finite(y,"y")
    return _half_squared_norm(1000*(Fraction(x)-Fraction(0.02)),Fraction(y)-3)

def scaled_quadratic(u: float, v: float) -> float:
    u,v=finite(u,"u"),finite(v,"v")
    return _half_squared_norm(Fraction(u),Fraction(v))

def to_scaled(x: float, y: float) -> tuple[float, float]:
    return (finite(1000*(finite(x,"x")-0.02),"u"),
            finite(finite(y,"y")-3,"v"))

def to_raw(u: float, v: float) -> tuple[float, float]:
    return (finite(0.02+finite(u,"u")/1000,"x"),
            finite(3+finite(v,"v"),"y"))

def _objective(x: float) -> Fraction:
    z = Fraction(x)
    return (z*z-1)**2 + Fraction(0.2)*z

def _report(value: Fraction) -> float:
    try:
        return float(value)
    except OverflowError as exc:
        raise ValueError("double-well result outside floating-point range") from exc

def double_well(x: float) -> float:
    return _report(_objective(finite(x, "x")))

def double_well_gradient(x: float) -> float:
    z = Fraction(finite(x, "x"))
    return _report(4*z*(z*z-1) + Fraction(0.2))

def local_descent(start: float, step: float = 0.05, tolerance: float = 1e-9,
                  max_iterations: int = 2000) -> Run:
    x=finite(start,"start")
    alpha=finite(step,"step")
    tol=finite(tolerance,"tolerance")
    if alpha<=0 or tol<0:
        raise ValueError("step must be positive and tolerance nonnegative")
    if type(max_iterations) is not int or not 1<=max_iterations<=100000:
        raise ValueError("invalid iteration budget")
    status="max_iterations"
    for k in range(max_iterations+1):
        g=double_well_gradient(x)
        if abs(g)<=tol:
            status="gradient_tolerance"
            break
        if k==max_iterations:
            break
        trial = x-alpha*g
        if not math.isfinite(trial):
            status = "nonfinite_trial"
            break
        # Compare before rounding, even if the rejected trial loss exceeds float range.
        if trial == x or _objective(trial) >= _objective(x):
            status = "no_descent"
            break
        x=trial
    return {"start":float(start),"x":x,"objective":double_well(x),
            "gradient":g,"curvature":_report(12*Fraction(x)**2-4),"iterations":k,
            "status":status,"runtime_certified":False}

def multistart(starts: tuple[float, ...] | list[float] = (-1.5,-0.5,0.5,1.5)) -> Pool:
    if not isinstance(starts,(tuple,list)) or not starts:
        raise ValueError("starts must be a nonempty sequence")
    runs: list[Run] = []
    rejected: list[Rejection] = []
    for index, start in enumerate(starts):
        x = finite(start, "start")
        try:
            double_well(x)
        except ValueError:
            # The starting objective cannot be reported. Do not invent a loss.
            rejected.append({"index": index, "start": x, "status": "loss_out_of_range"})
            continue
        runs.append(local_descent(x))
    successful=[run for run in runs if run["status"]=="gradient_tolerance" and run["curvature"] > 0]
    best=min(successful,key=lambda run:_objective(run["x"])) if successful else None
    return {"rejected_starts":rejected, "runs":runs,"best_observed":best,
            "global_optimality_certified":False}

def assessment() -> Assessment:
    u,v=to_scaled(0.021,4)
    return {"raw_loss":raw_quadratic(0.021,4),
            "scaled_loss":scaled_quadratic(u,v),
            "scaled_parameters":(u,v),
            "round_trip":to_raw(u,v),
            "raw_condition_number":1_000_000,
            "scaled_condition_number":1,
            "multistart":multistart(),
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
