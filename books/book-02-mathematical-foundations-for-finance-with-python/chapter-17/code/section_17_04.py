"""Book 02 Section 17.4: active-set regimes and complementarity."""
import json
from typing import TypedDict
from section_17_01 import finite as finite, variance as variance
from fractions import Fraction

TRANSITION=8/11

Solution = TypedDict("Solution", {
    "cap": float, "weights": tuple[float,float], "variance": float,
    "lambda": float, "multipliers": tuple[float,float,float], "regime": str,
    "exact_model_regime": str, "model_cap_active": bool,
    "model_cap_slack": float, "regime_basis": str
})

class Report(TypedDict):
    equality_residual: float
    inequalities: tuple[float,float,float]
    stationarity: tuple[float,...]
    complementarity: tuple[float,...]
    active: list[int]
    tolerance: float
    dual_multipliers: tuple[float,...]
    primal_violation: float
    dual_violation: float
    passes: bool

class Case(TypedDict):
    solution: Solution
    kkt: Report

class Assessment(TypedDict):
    transition: float
    cases: list[Case]
    relaxations: list[dict[str,float]]
    runtime_certified: bool
    independent_review_completed: bool

def optimal_portfolio(cap: float) -> Solution:
    u=finite(cap,"cap")
    if not 0<=u<=1:
        raise ValueError("cap must lie in [0,1]")
    exact_cap=Fraction(u)
    exact_x=min(exact_cap,Fraction(8,11))
    x,y=float(exact_x),float(1-exact_x)
    # Decimal-model rational dual formulas avoid subtracting near-equal
    # rounded gradient components at the cap transition.
    lam=float((8*exact_x-9)/50)
    mu=float(max(Fraction(0),(8-11*exact_x)/50))
    exact_regime=("degenerate_endpoint" if exact_cap==0 else
                  "binding" if exact_cap<Fraction(8,11) else "inactive")
    if u==0:
        regime="degenerate_endpoint"
    elif u<TRANSITION:
        regime="binding"
    elif u==TRANSITION:
        regime="weakly_active_transition"
    else:
        regime="inactive"
    return {"cap":u,"weights":(x,y),"variance":variance(x,y),
            "lambda":lam,"multipliers":(0.0,0.0,mu),"regime":regime,
            "exact_model_regime":exact_regime,
            "model_cap_active":exact_cap==exact_x,
            "model_cap_slack":float(exact_cap-exact_x),
            "regime_basis":"rounded_transition_display"}

def kkt_report(solution: Solution, tolerance: float = 1e-9) -> Report:
    tol=finite(tolerance,"tolerance")
    if tol<0:
        raise ValueError("tolerance must be nonnegative")
    weights,multipliers=solution["weights"],solution["multipliers"]
    if not isinstance(weights,(tuple,list)) or len(weights)!=2:
        raise ValueError("two weights required")
    if not isinstance(multipliers,(tuple,list)) or len(multipliers)!=3:
        raise ValueError("three inequality multipliers required")
    x,y=(finite(v,"weight") for v in weights)
    m=tuple(finite(v,"multiplier") for v in multipliers)
    lam=finite(solution["lambda"],"lambda")
    u=finite(solution["cap"],"cap")
    if not 0<=u<=1:
        raise ValueError("cap must lie in [0,1]")
    g=(-x,-y,x-u)
    exact_g=(-Fraction(x),-Fraction(y),Fraction(x)-Fraction(u))
    a,b=Fraction(x),Fraction(y)
    exact=((4*a+b)/50+Fraction(lam)-Fraction(m[0])+Fraction(m[2]),
           (a+9*b)/50+Fraction(lam)-Fraction(m[1]))
    try:
        stationarity=tuple(map(float,exact))
        if any(q and v == 0 for q,v in zip(exact,stationarity)):
            raise ValueError("stationarity residual underflow")
    except OverflowError as exc:
        raise ValueError("stationarity residual outside floating-point range") from exc
    products=tuple(Fraction(multiplier)*slack for multiplier,slack in zip(m,exact_g))
    try:
        complementary=tuple(map(float,products))
    except OverflowError as exc:
        raise ValueError("complementarity residual outside floating-point range") from exc
    if any(q and v == 0 for q,v in zip(products,complementary)):
        raise ValueError("complementarity residual underflow")
    equality=Fraction(x)+Fraction(y)-1
    try:
        displayed_equality=float(equality)
    except OverflowError as exc:
        raise ValueError("equality residual outside floating-point range") from exc
    primal = max(abs(equality), *exact_g)
    dual = max(0.0, -min(m))
    return {"equality_residual":displayed_equality,"inequalities":g,
            "tolerance":tol, "dual_multipliers":m,
            "primal_violation":float(primal), "dual_violation":dual,
            "stationarity":stationarity,"complementarity":complementary,
            "active":[i for i,v in enumerate(exact_g) if abs(v)<=tol],
            "passes":primal<=tol and dual<=tol
            and all(abs(v)<=tol for v in exact)
            and all(abs(v)<=tol for v in products)}

def value_function(cap: float) -> float:
    """Continuous optimum before rounding either portfolio weight."""
    u = Fraction(optimal_portfolio(cap)["cap"])
    x = min(u, Fraction(8,11))
    return float((11*x*x-16*x+9)/100)

def shadow_price(cap: float) -> float:
    return optimal_portfolio(cap)["multipliers"][2]

def assessment() -> Assessment:
    cases: list[Case] = []
    for u in (0.0,0.6,TRANSITION,0.9):
        s=optimal_portfolio(u)
        cases.append({"solution":s,"kkt":kkt_report(s)})
    relaxations = [{"initial_cap":u, "new_cap":v,
                    "marginal_prediction":shadow_price(u)*(v-u),
                    "actual_reduction":value_function(u)-value_function(v)}
                   for u,v in ((0.,0.01),(0.5,0.6),(0.5,0.9),(0.8,0.9))]
    return {"transition":TRANSITION,"cases":cases,"relaxations":relaxations,
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
