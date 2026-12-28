"""Book 02 Section 16.1: objectives and decision variables."""
import json
from collections.abc import Sequence
from typing import TypedDict
import math
from fractions import Fraction

def finite(value: object, name: str) -> float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        v=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

def model_price(rate: float) -> float:
    r=finite(rate,"rate")
    return _report(1000+2000*Fraction(r),"model price")

def _exact_error(rate: float, target: float) -> Fraction:
    r=Fraction(finite(rate,"rate"))
    y=Fraction(finite(target,"target"))
    return 2000*r+(1000-y)

def _report(value: Fraction, name: str) -> float:
    try:
        return float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc

def residual(rate: float, target: float = 1100) -> float:
    return _report(_exact_error(rate,target),"residual")

def loss(rate: float, target: float = 1100) -> float:
    return _report(_exact_error(rate,target)**2,"squared residual")

def gradient(rate: float, target: float = 1100) -> float:
    return _report(4000*_exact_error(rate,target),"loss gradient")

def hessian() -> float:
    return 8_000_000.0

def analytic_minimizer(target: float = 1100) -> float:
    y=finite(target,"target")
    return float((Fraction(y)-1000)/2000)

def weighted_loss(parameters: Sequence[float], targets: Sequence[float],
                  weights: Sequence[float]) -> float:
    """Evaluate one supplied rate per observation. Repeat a shared rate to fit one parameter."""
    if not all(isinstance(a,(list,tuple)) for a in (parameters,targets,weights)):
        raise TypeError("parameters, targets and weights must be sequences")
    if len(parameters)==0 or len(parameters)!=len(targets) or len(targets)!=len(weights):
        raise ValueError("sequences must be nonempty and have equal lengths")
    total=Fraction(0)
    for p,y,w in zip(parameters,targets,weights):
        e=_exact_error(p,y)
        weight=finite(w,"weight")
        if weight<=0:
            raise ValueError("weights must be positive")
        total+=Fraction(weight)*e*e
    return _report(total,"weighted loss")

def shared_minimizer(targets: Sequence[float], weights: Sequence[float]) -> float:
    """Fit one common rate by matching the weighted mean target."""
    if not isinstance(targets, (tuple,list)) or not isinstance(weights, (tuple,list)):
        raise TypeError("targets and weights must be sequences")
    if not targets or len(targets) != len(weights):
        raise ValueError("targets and weights must have equal nonzero length")
    numerator = denominator = Fraction(0)
    for y, w in zip(targets, weights):
        weight = Fraction(finite(w, "weight"))
        if weight <= 0:
            raise ValueError("weights must be positive")
        numerator += weight*(Fraction(finite(y, "target"))-1000)
        denominator += 2000*weight
    return _report(numerator/denominator, "shared minimizer")


def two_variable_objective(x: float, y: float, a: float, b: float) -> float:
    x,y,a,b=(finite(v,"quadratic input") for v in (x,y,a,b))
    dx,dy=Fraction(x)-Fraction(a),Fraction(y)-Fraction(b)
    return _report(2*dx*dx+3*dy*dy,"quadratic objective")

class Assessment(TypedDict):
    decision_variable: str
    target: float
    optimal_rate: float
    optimal_loss: float
    loss_at_004: float
    loss_at_006: float
    gradient_at_optimum: float
    hessian: float
    two_variable_optimum: tuple[float, float]
    two_variable_optimal_loss: float
    weighted_reference_loss: float
    shared_rate: float
    shared_loss: float
    runtime_certified: bool
    independent_review_completed: bool


def assessment() -> Assessment:
    targets = (1080, 1140)
    weights = (1, 2)
    shared = shared_minimizer(targets, weights)
    optimum=analytic_minimizer()
    return {
        "decision_variable":"rate",
        "target":1100,
        "optimal_rate":optimum,
        "optimal_loss":loss(optimum),
        "loss_at_004":loss(0.04),
        "loss_at_006":loss(0.06),
        "gradient_at_optimum":gradient(optimum),
        "hessian":hessian(),
        "two_variable_optimum":(2.0,3.0),
        "two_variable_optimal_loss":two_variable_objective(2,3,2,3),
        "weighted_reference_loss":weighted_loss((0.04,0.06),(1100,1100),(1,2)),
        "shared_rate":shared,
        "shared_loss":weighted_loss((shared,shared), targets, weights),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
