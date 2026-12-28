"""Book 02 Section 13.4: labeled orthogonal projection onto a line."""
from dataclasses import dataclass
from collections.abc import Sequence
from fractions import Fraction
from typing import TypedDict
import json
import math

def finite(value: float, name: str) -> float:
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} out of range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def ordered(values: object) -> None:
    if not isinstance(values, Sequence) or isinstance(values, (str, bytes, bytearray, memoryview)):
        raise TypeError("expected an ordered list or tuple")


def labels_checked(values: Sequence[str], name: str) -> tuple[str, ...]:
    ordered(values)
    result=tuple(values)
    if not result or any(type(v) is not str or not v.strip() for v in result):
        raise ValueError(f"{name}: nonempty labels required")
    if len(set(result))!=len(result):
        raise ValueError(f"{name}: duplicate labels")
    return result

@dataclass(frozen=True)
class FactorVector:
    labels: tuple[str, ...]
    values: tuple[float, ...]
    unit: str
    def __post_init__(self) -> None:
        ordered(self.values)
        labels=labels_checked(self.labels,"factor labels")
        values=tuple(self.values)
        if len(labels)!=len(values):
            raise ValueError("factor shape mismatch")
        if self.unit!="standardized_exposure":
            raise ValueError("factor unit mismatch")
        object.__setattr__(self,"labels",labels)
        object.__setattr__(self,"values",tuple(finite(v,"factor value") for v in values))
    def align(self, order: Sequence[str]) -> tuple[float, ...]:
        order=labels_checked(order,"factor order")
        if len(order)!=len(self.labels) or set(order)!=set(self.labels):
            raise ValueError("factor labels mismatch")
        values=dict(zip(self.labels,self.values))
        return tuple(values[k] for k in order)

class Projection(TypedDict):
    coefficient: float
    target: dict[str, float]
    projected: dict[str, float]
    residual_target_minus_projected: dict[str, float]
    distance_l2: float
    direction_dot_residual: float
    factor_pass: dict[str, bool]
    decision: str
    runtime_certified: bool


class Assessment(TypedDict):
    approximate: Projection
    exact: Projection
    independent_review_completed: bool


def rounded(value: Fraction) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError("projection result outside float range") from exc
    if value and result == 0:
        raise ValueError("nonzero projection result rounds to zero")
    return result


def project_line(direction: FactorVector, target: FactorVector,
                 tolerances: FactorVector) -> Projection:
    if not all(isinstance(v,FactorVector) for v in (direction,target,tolerances)):
        raise TypeError("FactorVector inputs required")
    order=direction.labels
    u=direction.values
    b=target.align(order)
    allowed=tolerances.align(order)
    if any(v<0 for v in allowed):
        raise ValueError("negative factor tolerance")
    # Preserve the values represented by the input floats through the policy test.
    axis = tuple(map(Fraction, u))
    denominator = sum((x*x for x in axis), Fraction())
    if not denominator:
        raise ValueError("zero direction")
    numerator = sum((x*y for x,y in zip(axis, map(Fraction, b), strict=True)), Fraction())
    t = numerator / denominator
    projection = tuple(t*x for x in axis)
    residual = tuple(Fraction(y)-x for y,x in zip(b, projection, strict=True))
    passed = {k: abs(z) <= Fraction(limit)
              for k,z,limit in zip(order, residual, allowed, strict=True)}
    dot = sum((x*z for x,z in zip(axis, residual, strict=True)), Fraction())
    coefficient = rounded(t)
    p = tuple(map(rounded, projection))
    r = tuple(map(rounded, residual))
    orthogonality = rounded(dot)
    distance = finite(math.hypot(*r), "residual distance")
    return {"coefficient":coefficient,
            "target":dict(zip(order,b)),
            "projected":dict(zip(order,p)),
            "residual_target_minus_projected":dict(zip(order,r)),
            "distance_l2":distance,
            "direction_dot_residual":orthogonality,
            "factor_pass":passed,
            "decision":"ACCEPT" if all(passed.values()) else "REJECT",
            "runtime_certified":False}

def assessment() -> Assessment:
    direction=FactorVector(("RATE","CREDIT"),(1,2),"standardized_exposure")
    target=FactorVector(("CREDIT","RATE"),(7,3),"standardized_exposure")
    limits=FactorVector(("CREDIT","RATE"),(0.1,0.5),"standardized_exposure")
    exact=FactorVector(("RATE","CREDIT"),(4,8),"standardized_exposure")
    return {"approximate":project_line(direction,target,limits),
            "exact":project_line(direction,exact,limits),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
