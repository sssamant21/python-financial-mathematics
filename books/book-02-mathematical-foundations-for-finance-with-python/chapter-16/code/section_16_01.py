"""Book 02 Section 16.1: objectives and decision variables."""
import json
import math
from fractions import Fraction

def finite(value,name):
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        v=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

def model_price(rate):
    r=finite(rate,"rate")
    return finite(1000*(1+2*r),"model price")

def _exact_error(rate,target):
    r=Fraction(finite(rate,"rate"))
    y=Fraction(finite(target,"target"))
    return 2000*r+(1000-y)

def _report(value,name):
    try:
        return float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc

def residual(rate,target=1100):
    return _report(_exact_error(rate,target),"residual")

def loss(rate,target=1100):
    return _report(_exact_error(rate,target)**2,"squared residual")

def gradient(rate,target=1100):
    return _report(4000*_exact_error(rate,target),"loss gradient")

def hessian():
    return 8_000_000.0

def analytic_minimizer(target=1100):
    y=finite(target,"target")
    return float((Fraction(y)-1000)/2000)

def weighted_loss(parameters,targets,weights):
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

def two_variable_objective(x,y,a,b):
    x,y,a,b=(finite(v,"quadratic input") for v in (x,y,a,b))
    dx,dy=Fraction(x)-Fraction(a),Fraction(y)-Fraction(b)
    return _report(2*dx*dx+3*dy*dy,"quadratic objective")

def assessment():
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
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
