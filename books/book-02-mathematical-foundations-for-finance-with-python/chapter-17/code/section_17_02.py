"""Book 02 Section 17.2: equality-constrained minimum-variance portfolio."""
import json
import math
from fractions import Fraction

def finite(x,name):
    if type(x) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        v=float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

def rounded(value,name):
    try:
        return float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc

def variance(w1,w2):
    a,b=finite(w1,"w1"),finite(w2,"w2")
    a,b=Fraction(a),Fraction(b)
    return rounded((4*a*a+2*a*b+9*b*b)/100,"variance")

def optimal_portfolio(budget=1.0):
    b=finite(budget,"budget")
    w1,w2=(8/11)*b,(3/11)*b
    value=variance(w1,w2)
    multiplier=-value_derivative(b) if b!=0 else 0.0
    return {"budget":b,"weights":(w1,w2),"variance":value,
            "multiplier":multiplier}

def residuals(w1,w2,multiplier,budget=1.0):
    a,c=finite(w1,"w1"),finite(w2,"w2")
    lam=finite(multiplier,"multiplier")
    b=finite(budget,"budget")
    return {"feasibility":rounded(Fraction(a)+Fraction(c)-Fraction(b),"feasibility"),
            "stationarity":(rounded((4*Fraction(a)+Fraction(c))/50+Fraction(lam),"stationarity1"),
                            rounded((Fraction(a)+9*Fraction(c))/50+Fraction(lam),"stationarity2"))}

def value_function(budget):
    b=finite(budget,"budget")
    return rounded(7*Fraction(b)**2/220,"optimal value")

def value_derivative(budget):
    b=finite(budget,"budget")
    return rounded(7*Fraction(b)/110,"value derivative") if b else b

def assessment():
    solution=optimal_portfolio()
    w1,w2=solution["weights"]
    return {"solution":solution,
            "residuals":residuals(w1,w2,solution["multiplier"]),
            "tangent_curvature":0.22,
            "value_derivative":value_derivative(1),
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
