"""Book 02 Section 17.9: auditable two-asset allocation decision engine."""
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict

Pair = tuple[float, float]
Vector = tuple[float, ...]


class Certificate(TypedDict):
    inputs: dict[str, object]
    tolerance: float
    tolerance_policy: str
    residual_units: dict[str, str]
    equality_residual: float
    inequality_residuals: Vector
    stationarity: Vector
    complementarity: Vector
    primal_violation: float
    dual_violation: float
    stationarity_norm: float
    complementarity_norm: float
    objective: float
    gradient: Pair
    positive_definite: bool
    passes: bool


Solution = TypedDict("Solution", {
    "caps": Pair, "feasible_interval": Pair, "weights": Pair, "variance": float,
    "lambda": float, "multipliers": Vector, "certificate": Certificate
})


class Financial(TypedDict):
    inputs: dict[str, object]
    weight_sum_tolerance: float
    expected_returns: Pair
    return_period: str
    monetary_unit: str
    expected_return: float
    signed_trades: Vector
    gross_turnover: float
    gross_traded_notional: float
    modeled_transaction_cost: float
    cost_convention: str
    cost_funding: str
    taxes_included: bool
    market_impact_included: bool


class Assessment(TypedDict):
    report_schema_version: int
    model: dict[str, object]
    allocation: Solution
    financial_report: Financial
    runtime_certified: bool
    independent_review_completed: bool


SIGMA=((0.04,0.01),(0.01,0.09))
RETURNS=(0.08,0.05)
BASELINE=Fraction(8,11)

def finite(value: object, name: str) -> float:
    if not isinstance(value,(int,float)) or type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x

def validate_caps(cap1: float, cap2: float) -> Pair:
    u,v=finite(cap1,"cap1"),finite(cap2,"cap2")
    if not (0<=u<=1 and 0<=v<=1) or Fraction(u)+Fraction(v)<1:
        raise ValueError("infeasible or invalid asset caps")
    return u,v

def display(q: Fraction) -> float:
    result = float(q)
    if q and not result:
        raise ValueError("nonzero report field underflow")
    return result


def objective(weights: Sequence[float]) -> float:
    x,y=(Fraction(finite(z,"weight")) for z in weights)
    return display((4*x*x+2*x*y+9*y*y)/100)


def gradient(weights: Sequence[float]) -> Pair:
    x,y=(Fraction(finite(z,"weight")) for z in weights)
    return display((4*x+y)/50), display((x+9*y)/50)


def verify_candidate(weights: Sequence[float], lam: float, multipliers: Sequence[float],
                     caps: Pair = (0.6,1.0), tol: float = 1e-9) -> Certificate:
    if len(weights)!=2 or len(multipliers)!=4 or len(caps)!=2:
        raise ValueError("expected two weights, four multipliers, and two caps")
    x,y=(Fraction(finite(z,"weight")) for z in weights)
    m=tuple(Fraction(finite(z,"multiplier")) for z in multipliers)
    lag=Fraction(finite(lam,"lambda"))
    u,v=map(Fraction,validate_caps(*caps))
    tol=finite(tol,"tolerance")
    if tol<0:
        raise ValueError("negative tolerance")
    # Reconstruct the fixed decimal model independently of the projection.
    a,b=map(lambda z: Fraction(str(z)), SIGMA[0])
    c,d=map(lambda z: Fraction(str(z)), SIGMA[1])
    pd = b==c and a>0 and a*d>b*c
    g=(-x,-y,x-u,y-v)
    grad=(2*a*x+(b+c)*y,(b+c)*x+2*d*y)
    stat=(grad[0]+lag-m[0]+m[2],grad[1]+lag-m[1]+m[3])
    comp=tuple(price*res for price,res in zip(m,g))
    eq=x+y-1
    primal=max(abs(eq),*g)
    dual=max(Fraction(0),-min(m))
    stationarity=max(map(abs,stat))
    complementary=max(map(abs,comp))
    return {"inputs":{"weights":(float(x),float(y)),"lambda":float(lag),
                      "multipliers":tuple(map(float,m)),"caps":(float(u),float(v))},
            "gradient":(display(grad[0]),display(grad[1])), "positive_definite":pd,
            "tolerance":tol,
            "tolerance_policy":"single absolute threshold across all four residual norms",
            "residual_units":{"primal_violation":"portfolio weight",
                              "dual_violation":"variance per unit weight",
                              "stationarity_norm":"variance per unit weight",
                              "complementarity_norm":"variance"},
            "equality_residual":display(eq),"inequality_residuals":tuple(map(display,g)),
            "stationarity":tuple(map(display,stat)),"complementarity":tuple(map(display,comp)),
            "primal_violation":display(primal),"dual_violation":display(dual),
            "stationarity_norm":display(stationarity),
            "complementarity_norm":display(complementary),
            "objective":display(a*x*x+(b+c)*x*y+d*y*y),
            "passes":pd and max(primal,dual,stationarity,complementary)<=tol}


def optimize(cap1: float = 0.6, cap2: float = 1.0) -> Solution:
    caps=validate_caps(cap1,cap2)
    hi,v=map(Fraction,caps)
    lo=1-v
    x=min(hi,max(lo,BASELINE))
    weights=(float(x),float(1-x))
    # The reduced derivative is the difference between gradient components.
    slope=(11*x-8)/50
    mu3=max(Fraction(0),-slope)
    mu4=max(Fraction(0),slope)
    lam=display(-(3*x+1)/50-mu3)
    multipliers=(0.,0.,display(mu3),display(mu4))
    cert=verify_candidate(weights,lam,multipliers,caps)
    value=objective(weights)
    if not cert["passes"] or cert["objective"]!=value or cert["gradient"]!=gradient(weights):
        raise ValueError("allocation failed independent verification")
    return {"caps":caps,"feasible_interval":(float(lo),float(hi)),
            "weights":weights,"variance":value,"lambda":lam,
            "multipliers":multipliers,"certificate":cert}


def financial_report(weights: Sequence[float], current: Sequence[float] = (0.5,0.5),
                     capital: float = 1000000.0, cost_bps: float = 10.0) -> Financial:
    if len(weights)!=2 or len(current)!=2:
        raise ValueError("two-asset portfolio required")
    w=tuple(finite(z,"target weight") for z in weights)
    old=tuple(finite(z,"current weight") for z in current)
    capital=finite(capital,"capital")
    cost_bps=finite(cost_bps,"cost_bps")
    if capital<=0 or cost_bps<0 or any(z<0 for z in w+old):
        raise ValueError("invalid capital, cost, or weight")
    if any(abs(Fraction(z[0])+Fraction(z[1])-1)>Fraction(1e-10) for z in (w,old)):
        raise ValueError("weights must sum to one")
    delta=tuple(Fraction(a)-Fraction(b) for a,b in zip(w,old))
    turnover=abs(delta[0])+abs(delta[1])
    gross=Fraction(capital)*turnover
    trades=tuple(display(Fraction(capital)*z) for z in delta)
    cost=display(gross*Fraction(cost_bps)/10000)
    return {"inputs":{"target_weights":w,"current_weights":old,
                      "capital":capital,"cost_bps":cost_bps},
            "weight_sum_tolerance":1e-10,"expected_returns":RETURNS,
            "return_period":"annual",
            "monetary_unit":"same unspecified currency as capital",
            "expected_return":display(Fraction(w[0])*Fraction(RETURNS[0])+Fraction(w[1])*Fraction(RETURNS[1])),
            "signed_trades":trades,"gross_turnover":display(turnover),
            "gross_traded_notional":display(gross),
            "modeled_transaction_cost":cost,
            "cost_funding":"external to invested capital",
            "cost_convention":"bps of gross traded notional",
            "taxes_included":False,"market_impact_included":False}

def assessment() -> Assessment:
    allocation=optimize()
    return {"report_schema_version":1,
            "model":{"asset_order":("asset_1","asset_2"),"covariance":SIGMA,
                     "expected_returns":RETURNS,"period":"annual",
                     "data_provenance":"synthetic fixed manuscript coefficients; no market data ingested",
                     "objective":"minimum variance; return and transaction cost excluded"},
            "allocation":allocation,
            "financial_report":financial_report(allocation["weights"]),
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
