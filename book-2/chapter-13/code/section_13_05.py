"""Book 02 Section 13.5: one-instrument ordinary least-squares objective."""
from collections.abc import Sequence
from fractions import Fraction
from typing import TypedDict
import json
import math

def finite(value: float, name: str) -> float:
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x

def ordered(items: object) -> None:
    if not isinstance(items, Sequence) or isinstance(items, (str, bytes, bytearray, memoryview)):
        raise TypeError("expected an ordered sequence")


def checked_labels(items: Sequence[str], name: str) -> tuple[str, ...]:
    ordered(items)
    result=tuple(items)
    if not result or any(type(x) is not str or not x.strip() for x in result):
        raise ValueError(f"{name}: nonempty labels required")
    if len(set(result))!=len(result):
        raise ValueError(f"{name}: duplicate labels")
    return result

def align(source: Sequence[str], values: Sequence[float],
          order: Sequence[str]) -> tuple[float, ...]:
    ordered(values)
    source=checked_labels(source,"source labels")
    order=checked_labels(order,"target labels")
    values=tuple(values)
    if len(source)!=len(values) or len(source)!=len(order) or set(source)!=set(order):
        raise ValueError("factor label or shape mismatch")
    mapping=dict(zip(source,(finite(v,"factor value") for v in values)))
    return tuple(mapping[k] for k in order)

class Solution(TypedDict):
    position: float
    exact_position: str
    achieved: dict[str, float]
    target: dict[str, float]
    unit: str
    limits: dict[str, float]
    residual_target_minus_achieved: dict[str, float]
    objective_half_squared_l2: float
    gradient: float
    factor_pass: dict[str, bool]
    decision: str
    runtime_certified: bool


class Assessment(TypedDict):
    reference: Solution
    independent_review_completed: bool


def rounded(value: Fraction, name: str) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if value and result == 0:
        raise ValueError(f"nonzero {name} rounds to zero")
    return result


def solve_one_column(factors: Sequence[str], sensitivity: Sequence[float],
                     target_labels: Sequence[str], target_values: Sequence[float],
                     tolerance_labels: Sequence[str], tolerance_values: Sequence[float],
                     unit: str = "standardized_exposure", *,
                     target_unit: str = "standardized_exposure",
                     tolerance_unit: str = "standardized_exposure") -> Solution:
    ordered(sensitivity)
    factors=checked_labels(factors,"factor labels")
    if unit != "standardized_exposure" or target_unit != unit or tolerance_unit != unit:
        raise ValueError("unsupported exposure unit")
    a=tuple(finite(v,"sensitivity") for v in sensitivity)
    if len(a)!=len(factors):
        raise ValueError("sensitivity shape mismatch")
    b=align(target_labels,target_values,factors)
    limits=align(tolerance_labels,tolerance_values,factors)
    if any(v<0 for v in limits):
        raise ValueError("negative tolerance")
    # Keep the minimizer exact for the represented inputs through the limit tests.
    axis = tuple(map(Fraction, a))
    denominator = sum((v*v for v in axis), Fraction())
    if not denominator:
        raise ValueError("zero sensitivity vector")
    numerator = sum((v*y for v,y in zip(axis, map(Fraction,b), strict=True)), Fraction())
    q = numerator / denominator
    exposure = tuple(v*q for v in axis)
    r = tuple(Fraction(y)-p for y,p in zip(b, exposure, strict=True))
    loss = sum((z*z for z in r), Fraction()) / 2
    derivative = -sum((v*z for v,z in zip(axis,r,strict=True)), Fraction())
    passed = {k: abs(z) <= Fraction(limit)
              for k,z,limit in zip(factors,r,limits,strict=True)}
    return {
        "position": rounded(q, "position"), "exact_position": str(q),
        "target": dict(zip(factors,b)), "limits": dict(zip(factors,limits)), "unit": unit,
        "achieved": {k: rounded(p,"exposure") for k,p in zip(factors,exposure)},
        "residual_target_minus_achieved": {k: rounded(z,"residual") for k,z in zip(factors,r)},
        "objective_half_squared_l2": rounded(loss,"objective"),
        "gradient": rounded(derivative,"gradient"),
        "factor_pass": passed, "decision": "ACCEPT" if all(passed.values()) else "REJECT",
        "runtime_certified": False,
    }


def assessment() -> Assessment:
    reference=solve_one_column(("RATE","CREDIT"),(1,2),
                               ("CREDIT","RATE"),(7,3),
                               ("CREDIT","RATE"),(0.1,0.5))
    return {"reference":reference,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
