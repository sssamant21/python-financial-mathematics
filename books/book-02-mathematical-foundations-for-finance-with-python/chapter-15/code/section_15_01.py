"""Book 02 Section 15.1: functions of several variables."""
import json
import math
from typing import TypedDict


class Assessment(TypedDict):
    reference_value: float
    higher_rate_value: float
    scenario_difference: float
    reference_present_value: float
    scenario_grid: tuple[tuple[float, ...], ...]
    recovered_rate: float
    runtime_certified: bool
    independent_review_completed: bool


def finite(value: object, name: str) -> float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        converted=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(converted):
        raise ValueError(f"{name} must be finite")
    return converted

def _scaled_exp(amount: float, exponent: float) -> float:
    if amount == 0:
        return amount
    # Beyond ±1500 even the smallest/largest nonzero binary64 cannot offset growth/decay.
    if exponent > 1500:
        raise OverflowError
    if exponent < -1500:
        return math.copysign(0.0, amount)
    if abs(exponent) <= 700:
        return amount * math.exp(exponent)
    # Four monotone steps keep each exponential factor normal.
    factor = math.exp(exponent / 4)
    return amount * factor * factor * factor * factor

def account_value(principal: float, annual_rate: float, years: float) -> float:
    p=finite(principal,"principal")
    r=finite(annual_rate,"annual rate")
    t=finite(years,"years")
    if p<0 or t<0:
        raise ValueError("principal and years must be nonnegative")
    try:
        result=_scaled_exp(p,r*t)
    except OverflowError as exc:
        raise ValueError("account value overflow") from exc
    return finite(result,"account value")

def present_value(cash_flow: float, annual_rate: float, years: float) -> float:
    f=finite(cash_flow,"cash flow")
    r=finite(annual_rate,"annual rate")
    t=finite(years,"years")
    if t<0:
        raise ValueError("years must be nonnegative")
    try:
        result=_scaled_exp(f,-r*t)
    except OverflowError as exc:
        raise ValueError("present value overflow") from exc
    return finite(result,"present value")

def rate_for_target(principal: float, target: float, years: float) -> float:
    p=finite(principal,"principal")
    c=finite(target,"target")
    t=finite(years,"years")
    if p<=0 or c<=0 or t<=0:
        raise ValueError("principal, target, and years must be positive")
    # Near equality, forming c/p first can lose much of the small change.
    if abs(c-p) <= p/2:
        growth = math.log1p((c-p)/p)
    else:
        ratio = c/p
        growth = math.log(ratio) if 2.0**-1022 <= ratio < math.inf else math.log(c)-math.log(p)
    rate = finite(growth/t, "recovered rate")
    if c != p and rate == 0:
        raise ValueError("nonzero recovered rate rounds to zero")
    return rate

def assessment() -> Assessment:
    rates=(0.0,0.05,0.10)
    horizons=(1.0,2.0)
    return {
        "reference_value":account_value(1000,0.05,2),
        "higher_rate_value":account_value(1000,0.06,2),
        "scenario_difference":account_value(1000,0.06,2)-account_value(1000,0.05,2),
        "reference_present_value":present_value(1000,0.05,2),
        "scenario_grid":tuple(tuple(account_value(1000,r,t) for t in horizons)
                              for r in rates),
        "recovered_rate":rate_for_target(1000,1000*math.exp(0.1),2),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
