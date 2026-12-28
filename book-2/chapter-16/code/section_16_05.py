"""Book 02 Section 16.5: reproducible gradient descent lab."""
import json
from collections.abc import Callable
from typing import TypedDict
from section_16_01 import finite as finite
from fractions import Fraction

Scalar = Callable[[float], float]

class Record(TypedDict):
    iteration: int
    x: float
    objective: float
    gradient: float
    step_norm: float

class Result(TypedDict):
    x: float
    objective: float
    gradient: float
    iterations: int
    status: str
    history: list[Record]
    runtime_certified: bool

class Trial(TypedDict):
    step: float
    new_x: float
    new_objective: float
    status: str
    backtracks: int

class Assessment(TypedDict):
    first_five_rates: tuple[float, ...]
    optimal_rate: float
    final_rate: float
    final_loss: float
    iterations: int
    status: str
    armijo: Trial
    runtime_certified: bool
    independent_review_completed: bool

def _report(value: Fraction) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError("quadratic result outside floating-point range") from exc
    if result == 0 and value != 0:
        raise ValueError("nonzero quadratic result rounded to zero")
    return result

def normalized_loss(rate: float) -> float:
    return quadratic_loss(rate)

def normalized_gradient(rate: float) -> float:
    return quadratic_gradient(rate)

def quadratic_loss(x: float, a: float = 2.0, b: float = 0.05) -> float:
    x,a,b=(finite(v,"quadratic input") for v in (x,a,b))
    if a<=0:
        raise ValueError("quadratic curvature must be positive")
    return _report(Fraction(a)*(Fraction(x)-Fraction(b))**2/2)

def quadratic_gradient(x: float, a: float = 2.0, b: float = 0.05) -> float:
    x,a,b=(finite(v,"quadratic input") for v in (x,a,b))
    if a<=0:
        raise ValueError("quadratic curvature must be positive")
    return _report(Fraction(a)*(Fraction(x)-Fraction(b)))

def gradient_descent(x0: float, objective: Scalar, gradient: Scalar, step: float = 0.25,
                     tolerance: float = 1e-9, max_iterations: int = 100) -> Result:
    x=finite(x0,"initial point")
    alpha=finite(step,"step")
    tol=finite(tolerance,"tolerance")
    if alpha<=0 or tol<0:
        raise ValueError("step must be positive and tolerance nonnegative")
    if type(max_iterations) is not int or max_iterations<1 or max_iterations>100000:
        raise ValueError("max_iterations must be an integer from 1 to 100000")
    history: list[Record] = []
    status="max_iterations"
    for k in range(max_iterations+1):
        f=finite(objective(x),"objective")
        g=finite(gradient(x),"gradient")
        step_norm=finite(abs(x-history[-1]["x"]),"step norm") if history else 0.0
        history.append({"iteration":k,"x":x,"objective":f,"gradient":g,"step_norm":step_norm})
        if abs(g)<=tol:
            status="gradient_tolerance"
            break
        if k==max_iterations:
            break
        trial=finite(x-alpha*g,"updated point")
        if trial==x:
            status="stagnation"
            break
        x=trial
    return {"x":x,"objective":history[-1]["objective"],
            "gradient":history[-1]["gradient"],"iterations":len(history)-1,
            "status":status,"history":history,"runtime_certified":False}

def armijo_step(x: float, objective: Scalar, gradient: Scalar, initial_step: float = 1.0,
                shrink: float = 0.5, c: float = 1e-4, max_backtracks: int = 30) -> Trial:
    x=finite(x,"x")
    alpha=finite(initial_step,"initial_step")
    beta=finite(shrink,"shrink")
    c=finite(c,"c")
    if alpha<=0 or not 0<beta<1 or not 0<c<1:
        raise ValueError("invalid Armijo parameters")
    if type(max_backtracks) is not int or not 0<=max_backtracks<=1000:
        raise ValueError("invalid backtracking budget")
    f0=finite(objective(x),"objective")
    g=finite(gradient(x),"gradient")
    if g==0:
        return {"step":0.0,"new_x":x,"new_objective":f0,"status":"stationary","backtracks":0}
    for attempt in range(max_backtracks+1):
        trial=finite(x-alpha*g,"trial point")
        if trial==x:
            return {"step":0.0,"new_x":x,"new_objective":f0,
                    "status":"stagnation","backtracks":attempt}
        ft=finite(objective(trial),"trial objective")
        # Compare the decrease in represented objective values before rounding.
        if ft<f0 and Fraction(f0)-Fraction(ft)>=Fraction(c)*Fraction(alpha)*Fraction(g)**2:
            return {"step":alpha,"new_x":trial,"new_objective":ft,
                    "status":"accepted","backtracks":attempt}
        if attempt<max_backtracks:
            alpha=finite(alpha*beta,"reduced step")
    return {"step":0.0,"new_x":x,"new_objective":f0,
            "status":"line_search_failed","backtracks":max_backtracks}

def assessment() -> Assessment:
    result=gradient_descent(0.0,normalized_loss,normalized_gradient,
                            step=0.25,tolerance=1e-9,max_iterations=100)
    return {"first_five_rates":tuple(h["x"] for h in result["history"][:5]),
            "optimal_rate":0.05,"final_rate":result["x"],
            "final_loss":result["objective"],
            "iterations":result["iterations"],"status":result["status"],
            "armijo":armijo_step(0.0,normalized_loss,normalized_gradient),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
