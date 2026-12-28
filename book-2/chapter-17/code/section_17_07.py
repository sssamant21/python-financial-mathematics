"""Book 02 Section 17.7: financial allocation assumption audit."""
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict

Pair = tuple[float, float]

class Allocation(TypedDict):
    weights: Pair
    variance: float
    expected_return: float
    caps: Pair
    feasible: bool

class Trades(TypedDict):
    signed_trades: Pair
    gross_turnover: float
    gross_traded_notional: float
    modeled_cost: float
    within_limits: tuple[bool, bool] | None

class Assessment(TypedDict):
    covariance_valid: bool
    allocation: Allocation
    trades: Trades
    assumptions: dict[str, object]
    runtime_certified: bool
    independent_review_completed: bool

SIGMA=((0.04,0.01),(0.01,0.09))
EXPECTED_RETURNS=(0.08,0.05)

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

def covariance_valid(matrix: object = SIGMA) -> bool:
    if not isinstance(matrix,(tuple,list)) or len(matrix)!=2 or any(
        not isinstance(row,(tuple,list)) or len(row)!=2 for row in matrix
    ):
        raise ValueError("2x2 covariance required")
    a,b=finite(matrix[0][0],"sigma11"),finite(matrix[0][1],"sigma12")
    c,d=finite(matrix[1][0],"sigma21"),finite(matrix[1][1],"sigma22")
    # Exact symmetry and principal-minor sign for the represented inputs.
    return b == c and a >= 0 and d >= 0 and Fraction(a)*Fraction(d) >= Fraction(b)**2

def report_number(value: Fraction, name: str) -> float:
    """Round a complete rational result, rejecting lost nonzero or overflow."""
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(result) or (value != 0 and result == 0):
        raise ValueError(f"{name} outside floating-point range")
    return result

def variance(weights: Sequence[float]) -> float:
    w1,w2=weights
    x,y=Fraction(finite(w1,"w1")),Fraction(finite(w2,"w2"))
    a,b,d=map(Fraction,(SIGMA[0][0],SIGMA[0][1],SIGMA[1][1]))
    return report_number(a*x*x+2*b*x*y+d*y*y,"variance")

def allocation(cap1: float = 0.6, cap2: float = 1.0) -> Allocation:
    u,v=finite(cap1,"cap1"),finite(cap2,"cap2")
    exact_u,exact_v=Fraction(u),Fraction(v)
    if not 0<=u<=1 or not 0<=v<=1 or exact_u+exact_v<1:
        raise ValueError("invalid or infeasible position caps")
    # Project the stated closed-form optimum onto the exact represented-cap
    # interval; round both complementary weights independently for reporting.
    exact_x=min(exact_u,max(1-exact_v,Fraction(8,11)))
    x,y=float(exact_x),float(1-exact_x)
    r1,r2=map(Fraction,EXPECTED_RETURNS)
    return {"weights":(x,y),"variance":variance((x,y)),
            "expected_return":report_number(r1*Fraction(x)+r2*Fraction(y),"expected return"),
            "caps":(u,v),"feasible":x>=0 and y>=0 and x<=u and y<=v
            and abs(Fraction(x)+Fraction(y)-1)<=Fraction(1e-12)}

def trade_report(target: Sequence[float] = (0.6,0.4),
                 current: Sequence[float] = (0.5,0.5),
                 capital: float = 1000000.0, cost_bps: float = 10.0,
                 *, limits: Pair | None = None) -> Trades:
    if len(target)!=2 or len(current)!=2:
        raise ValueError("two-asset weights required")
    t=tuple(finite(x,"target weight") for x in target)
    c=tuple(finite(x,"current weight") for x in current)
    cash=finite(capital,"capital")
    bps=finite(cost_bps,"cost_bps")
    if cash<=0 or bps<0 or any(x<0 for x in t+c):
        raise ValueError("invalid capital, cost, or weights")
    if any(abs(Fraction(w[0])+Fraction(w[1])-1)>Fraction(1e-10) for w in (t,c)):
        raise ValueError("target and current weights must sum to one")
    exact_cash=Fraction(cash)
    changes=tuple(Fraction(a)-Fraction(b) for a,b in zip(t,c))
    turnover=abs(changes[0])+abs(changes[1])
    buy_sell=(exact_cash*changes[0],exact_cash*changes[1])
    trades=(report_number(buy_sell[0],"signed trade"),
            report_number(buy_sell[1],"signed trade"))
    within=None
    if limits is not None:
        if len(limits)!=2:
            raise ValueError("two order limits required")
        first,second=(finite(v,"order limit") for v in limits)
        if min(first,second)<0:
            raise ValueError("order limits must be nonnegative")
        within=(abs(buy_sell[0])<=Fraction(first),abs(buy_sell[1])<=Fraction(second))
    gross=exact_cash*turnover
    return {"signed_trades":trades,"within_limits":within,
            "gross_turnover":report_number(turnover,"gross turnover"),
            "gross_traded_notional":report_number(gross,"gross traded notional"),
            "modeled_cost":report_number(gross*Fraction(bps)/10000,"modeled cost")}

def assessment() -> Assessment:
    p=allocation()
    limits=(80000.,120000.)
    return {"covariance_valid":covariance_valid(),
            "allocation":p,"trades":trade_report(p["weights"],limits=limits),
            "assumptions":{"return_horizon":"annual","return_type":"simple",
                           "expected_returns":EXPECTED_RETURNS,"covariance":SIGMA,
                           "capital_usd":1000000.0,"current_weights":(0.5,0.5),
                           "daily_order_limits_usd":limits,"cost_bps":10.0,
                           "cost_funding":"external to invested capital",
                           "trade_budget_tolerance":1e-10,
                           "cost_convention":"bps of gross traded notional",
                           "taxes_included":False,"market_impact_included":False},
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
