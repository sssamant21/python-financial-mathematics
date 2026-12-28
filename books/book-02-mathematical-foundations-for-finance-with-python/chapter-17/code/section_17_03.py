"""Book 02 Section 17.3: KKT certificate for capped portfolio."""
import json
from collections.abc import Sequence
from typing import TypedDict
from fractions import Fraction

from section_17_01 import finite as finite, variance as variance

Solution = TypedDict("Solution", {
    "weights": tuple[float,float], "variance": float, "lambda": float,
    "multipliers": tuple[float,float,float], "cap": float, "model_cap_active": bool
})

class Report(TypedDict):
    equality_residual: float
    inequality_residuals: tuple[float,float,float]
    dual_multipliers: tuple[float,...]
    stationarity: tuple[float,...]
    complementarity: tuple[float,...]
    tolerance: float
    passes: bool

class Scalar(TypedDict):
    x: float
    objective: float
    multipliers: tuple[float,float]
    stationarity: float

class Assessment(TypedDict):
    solution: Solution
    kkt: Report
    scalar: Scalar
    cap_step: float
    centered_sensitivity: float
    runtime_certified: bool
    independent_review_completed: bool

def portfolio(cap: float = 0.6) -> Solution:
    u=finite(cap,"cap")
    if not 0<=u<=1:
        raise ValueError("cap must be in [0,1]")
    # Solve in the continuous model before rounding the primal and dual values.
    x = min(Fraction(u), Fraction(8,11))
    w1, w2 = float(x), float(1-x)
    lam = float((8*x-9)/50)
    mu_cap = float((8-11*x)/50)
    return {"weights":(w1,w2),"variance":variance(w1,w2),
            "lambda":lam,"multipliers":(0.0,0.0,mu_cap),"cap":u,
            "model_cap_active":x==Fraction(u)}

def kkt_report(weights: Sequence[float], lam: float, multipliers: Sequence[float],
               cap: float = 0.6, tolerance: float = 1e-9) -> Report:
    if not isinstance(weights,(tuple,list)) or len(weights)!=2:
        raise ValueError("two weights required")
    if not isinstance(multipliers,(tuple,list)) or len(multipliers)!=3:
        raise ValueError("three inequality multipliers required")
    x,y=(finite(v,"weight") for v in weights)
    lam=finite(lam,"lambda")
    m=tuple(finite(v,"multiplier") for v in multipliers)
    u=finite(cap,"cap")
    tol=finite(tolerance,"tolerance")
    if not 0<=u<=1 or tol<0:
        raise ValueError("invalid cap or tolerance")
    g=(-x,-y,x-u)
    a,b=Fraction(x),Fraction(y)
    exact=((4*a+b)/50+Fraction(lam)-Fraction(m[0])+Fraction(m[2]),
           (a+9*b)/50+Fraction(lam)-Fraction(m[1]))
    try:
        stationarity=tuple(map(float,exact))
        if any(q and v == 0 for q,v in zip(exact,stationarity)):
            raise ValueError("stationarity residual underflow")
    except OverflowError as exc:
        raise ValueError("stationarity residual outside floating-point range") from exc
    products=tuple(Fraction(multiplier)*slack for multiplier,slack
                   in zip(m,(-a,-b,a-Fraction(u))))
    try:
        complementary=tuple(map(float,products))
    except OverflowError as exc:
        raise ValueError("complementarity residual outside floating-point range") from exc
    if any(q and v == 0 for q,v in zip(products,complementary)):
        raise ValueError("complementarity residual underflow")
    try:
        equality=float(a+b-1)  # a and b are the exact represented weights
    except OverflowError as exc:
        raise ValueError("equality residual outside floating-point range") from exc
    finite(equality,"equality residual")
    for field,values in (("inequality",g),("stationarity",stationarity),("complementarity",complementary)):
        for value in values:
            finite(value,field+" residual")
    return {"tolerance":tol,"equality_residual":equality,"inequality_residuals":g,
            "dual_multipliers":m,"stationarity":stationarity,
            "complementarity":complementary,
            "passes":abs(a+b-1)<=tol and all(v<=tol for v in (-a,-b,a-Fraction(u)))
            and all(v>=-tol for v in m)
            and all(abs(v)<=tol for v in exact)
            and all(abs(v)<=tol for v in products)}

def scalar_example() -> Scalar:
    x=0.6
    mu_lower=0.0
    mu_upper=0.4
    return {"x":x,"objective":(x-0.8)**2,
            "multipliers":(mu_lower,mu_upper),
            "stationarity":2*(x-0.8)-mu_lower+mu_upper}

def assessment() -> Assessment:
    solution=portfolio()
    step = 1/1024
    slope = (portfolio(0.6+step)["variance"]-portfolio(0.6-step)["variance"])/(2*step)
    return {"solution":solution, "cap_step":step, "centered_sensitivity":slope,
            "kkt":kkt_report(solution["weights"],solution["lambda"],
                             solution["multipliers"],solution["cap"]),
            "scalar":scalar_example(),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
