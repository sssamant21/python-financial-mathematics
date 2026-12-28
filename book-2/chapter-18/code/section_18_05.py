"""Book 02 Section 18.5: multiple IRRs and cash-flow root scanning."""
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict
from section_18_03 import Result, bisection

Flows = Sequence[float]
Pair = tuple[float, float]


class Scan(TypedDict):
    brackets: list[Pair]
    exact_grid_roots: list[float]
    grid: list[float]
    npv_values: list[float]
    exhaustive: bool
    grid_steps: int


class Policy(TypedDict):
    absolute_rate_tolerance: float
    comparison: str
    merged_count: int


class Discovery(TypedDict):
    roots: list[float]
    candidate_roots: list[float]
    scan: Scan
    refinements: list[Result]
    deduplication: Policy
    completeness_certified: bool


class Assessment(TypedDict):
    cash_flows: Flows
    rate_convention: str
    numerator_coefficients_descending: tuple[int, int, int]
    discovered: Discovery
    analytical_roots: Pair
    npv_at_15_percent: float
    required_rate_profile: list[Pair]
    repeated_root: dict[str, object]
    runtime_certified: bool
    independent_review_completed: bool


CASH_FLOWS=(-100.0,230.0,-132.0)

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

def validate_flows(flows: Flows) -> tuple[float, ...]:
    if not isinstance(flows,(tuple,list)) or len(flows)<2:
        raise ValueError("at least two dated cash flows required")
    values=tuple(finite(x,"cash flow") for x in flows)
    if not any(x!=0 for x in values):
        raise ValueError("all-zero cash flows do not define a unique IRR")
    return values

def npv(rate: float, flows: Flows = CASH_FLOWS) -> float:
    r=finite(rate,"rate")
    values=validate_flows(flows)
    if r<=-1:
        raise ValueError("rate must exceed -1")
    return _periodic_value(r,values)

def periodic_npv(rate: float, flows: Flows) -> float:
    """Valuation API: nonempty finite cash flows, including zero/single flows."""
    r=finite(rate,"rate")
    if r<=-1 or not isinstance(flows,(tuple,list)) or not flows:
        raise ValueError("invalid rate or cash flows")
    values=tuple(finite(c,"cash flow") for c in flows)
    return _periodic_value(r,values)

def _periodic_value(r: float, values: Flows) -> float:
    # Integer periods make NPV a rational polynomial for represented inputs.
    # Round only the complete Horner result, so cancellation cannot invent
    # exact grid roots in a closely spaced or repeated-root example.
    z=1/(1+Fraction(r))
    exact=Fraction(0)
    for cash_flow in reversed(values):
        exact=exact*z+Fraction(cash_flow)
    try:
        result=float(exact)
    except OverflowError as exc:
        raise ValueError("NPV outside floating-point range") from exc
    if exact and result==0:
        raise ValueError("nonzero NPV underflows floating-point range")
    return finite(result,"NPV")

def opposite(a: float, b: float) -> bool:
    return (a<0<b) or (b<0<a)

def scan_brackets(flows: Flows, low: float=0.0, high: float=0.3, steps: int=30) -> Scan:
    values=validate_flows(flows)
    lo,hi=finite(low,"low"),finite(high,"high")
    if lo<=-1 or hi<=lo or type(steps) is not int or steps<1:
        raise ValueError("invalid scan interval or steps")
    # Form each finite endpoint interpolation before final float rounding;
    # width*i can overflow even when every requested grid point is finite.
    lower=Fraction(lo);span=Fraction(hi)-lower
    xs=[float(lower+span*Fraction(i,steps)) for i in range(steps+1)]
    if any(a>=b for a,b in zip(xs,xs[1:])):
        raise ValueError("scan grid collapses in floating-point representation")
    ys=[npv(x,values) for x in xs]
    brackets=[]
    exact=[]
    for i,(x,y) in enumerate(zip(xs,ys)):
        if y==0:
            exact.append(x)
        if i and opposite(ys[i-1],y):
            brackets.append((xs[i-1],x))
    return {"brackets":brackets,"exact_grid_roots":exact,
            "grid":xs,"npv_values":ys,
            "exhaustive":False,"grid_steps":steps}

def _refine(flows: Flows, a: float, b: float, width_tol: float=1e-12,
            max_iter: int=200) -> Result:
    values = validate_flows(flows)
    result = bisection(lambda r: npv(r,values),a,b,width_tol,0.,max_iter)
    if result["status"]=="stagnation":
        raise ArithmeticError("floating-point stagnation")
    if result["status"]=="max_iter":
        raise ArithmeticError("maximum iterations reached")
    return result


def bisect_npv(flows: Flows, a: float, b: float, width_tol: float=1e-12,
               max_iter: int=200) -> float:
    return _refine(flows,a,b,width_tol,max_iter)["root"]


def discover_roots(flows: Flows=CASH_FLOWS, low: float=0.0, high: float=0.3,
                   steps: int=30, dedup_tol: float=1e-9) -> Discovery:
    tolerance=finite(dedup_tol,"dedup_tol")
    if tolerance<0:
        raise ValueError("dedup_tol must be nonnegative")
    scanned=scan_brackets(flows,low,high,steps)
    candidates=list(scanned["exact_grid_roots"])
    refinements=[_refine(flows,a,b) for a,b in scanned["brackets"]]
    candidates.extend(row["root"] for row in refinements)
    candidates.sort()
    distinct: list[float]=[]
    for x in candidates:
        if not distinct or abs(Fraction(x)-Fraction(distinct[-1]))>Fraction(tolerance):
            distinct.append(x)
    return {"roots":distinct,"candidate_roots":candidates,"scan":scanned,"refinements":refinements,
            "deduplication":{"absolute_rate_tolerance":tolerance,
                             "comparison":"exact represented-float distance to last retained candidate; strictly greater retains",
                             "merged_count":len(candidates)-len(distinct)},
            "completeness_certified":False}

def assessment() -> Assessment:
    roots=discover_roots()
    repeated=(-1.,2.,-1.)
    return {"cash_flows":CASH_FLOWS,"discovered":roots,
            "rate_convention":"effective per equal period, r > -1",
            "numerator_coefficients_descending":(-100,30,-2),
            "required_rate_profile":[(r,npv(r)) for r in (.05,.15,.25)],
            "repeated_root":{"flows":repeated,"double_root":0.,
                             "grid_hit":scan_brackets(repeated,-.5,.5,2),
                             "grid_miss":scan_brackets(repeated,-.5,.5,3)},
            "analytical_roots":(0.1,0.2),
            "npv_at_15_percent":npv(0.15),
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
