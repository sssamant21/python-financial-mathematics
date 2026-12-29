"""Book 02 Section 17.2: equality-constrained minimum-variance portfolio."""
import json
from typing import TypedDict
from fractions import Fraction

from section_17_01 import finite as finite

class Portfolio(TypedDict):
    budget: float
    weights: tuple[float, float]
    variance: float
    multiplier: float

class Residuals(TypedDict):
    feasibility: float
    stationarity: tuple[float, float]

class Assessment(TypedDict):
    solution: Portfolio
    residuals: Residuals
    tangent_curvature: float
    value_derivative: float
    budget_step: float
    centered_sensitivity: float
    runtime_certified: bool
    independent_review_completed: bool

def rounded(value: Fraction, name: str) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if value and result == 0:
        raise ValueError(f"{name} underflows floating-point range")
    return result

def variance(w1: float, w2: float) -> float:
    a,b=Fraction(finite(w1,"w1")),Fraction(finite(w2,"w2"))
    return rounded((4*a*a+2*a*b+9*b*b)/100,"variance")

def optimal_portfolio(budget: float = 1.0) -> Portfolio:
    b=finite(budget,"budget")
    w1 = rounded(8*Fraction(b)/11,"w1")
    w2 = rounded(3*Fraction(b)/11,"w2")
    value=variance(w1,w2)
    multiplier=-value_derivative(b) if b!=0 else 0.0
    return {"budget":b,"weights":(w1,w2),"variance":value,
            "multiplier":multiplier}

def residuals(w1: float, w2: float, multiplier: float, budget: float = 1.0) -> Residuals:
    a,c=finite(w1,"w1"),finite(w2,"w2")
    lam=finite(multiplier,"multiplier")
    b=finite(budget,"budget")
    return {"feasibility":rounded(Fraction(a)+Fraction(c)-Fraction(b),"feasibility"),
            "stationarity":(rounded((4*Fraction(a)+Fraction(c))/50+Fraction(lam),"stationarity1"),
                            rounded((Fraction(a)+9*Fraction(c))/50+Fraction(lam),"stationarity2"))}

def value_function(budget: float) -> float:
    b=finite(budget,"budget")
    return rounded(7*Fraction(b)**2/220,"optimal value")

def value_derivative(budget: float) -> float:
    b=finite(budget,"budget")
    return rounded(7*Fraction(b)/110,"value derivative") if b else b

def assessment() -> Assessment:
    solution=optimal_portfolio()
    w1,w2=solution["weights"]
    step = 1/64
    slope = (optimal_portfolio(1+step)["variance"] -
             optimal_portfolio(1-step)["variance"])/(2*step)
    return {"solution":solution,
            "budget_step":step, "centered_sensitivity":slope,
            "residuals":residuals(w1,w2,solution["multiplier"]),
            "tangent_curvature":2*variance(1,-1),
            "value_derivative":value_derivative(1),
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
