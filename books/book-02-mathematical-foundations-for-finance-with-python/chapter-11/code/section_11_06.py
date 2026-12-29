"""Section 11.6: label-safe projection onto a direction."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction
from decimal import Decimal, Context, localcontext, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow

from collections.abc import Sequence
from typing import TypedDict


class Assessment(TypedDict):
    projection_coefficient_USD: float
    signed_scalar_projection_USD: float
    projected_exposures_USD: dict[str, float]
    residual_exposures_USD: dict[str, float]
    residual_norm_USD: float
    relative_residual_norm: float
    residual_dot_direction: float
    pythagorean_squared_error: float
    runtime_certified: bool
    independent_review_completed: bool


def finite(value: float, name: str) -> float:
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def _require_sequence(items: object) -> None:
    if not isinstance(items, Sequence) or isinstance(items, (str, bytes, bytearray, memoryview)):
        raise TypeError("supply an ordered sequence such as a list or tuple")


def _labels(items: Sequence[str]) -> tuple[str, ...]:
    _require_sequence(items)
    labels = tuple(items)
    if not labels or any(type(key) is not str or not key.strip() for key in labels):
        raise ValueError("labels must be nonempty strings")
    if len(set(labels)) != len(labels):
        raise ValueError("duplicate labels")
    return labels


@dataclass(frozen=True, init=False)
class Vector:
    labels: tuple[str, ...]
    values: tuple[float, ...]
    unit: str
    axis: str

    def __init__(self, labels: Sequence[str], values: Sequence[float],
                 unit: str, axis: str = "asset") -> None:
        keys = _labels(labels)
        _require_sequence(values)
        components = tuple(values)
        if len(keys) != len(components):
            raise ValueError("labels and values must have equal lengths")
        if type(unit) is not str or not unit.strip():
            raise ValueError("unit must be nonempty")
        if type(axis) is not str or not axis.strip():
            raise ValueError("axis must be nonempty")
        object.__setattr__(self, "labels", keys)
        object.__setattr__(self, "values", tuple(finite(v, "component") for v in components))
        object.__setattr__(self, "unit", unit)
        object.__setattr__(self, "axis", axis)

    def align(self, labels: Sequence[str]) -> "Vector":
        target = _labels(labels)
        if set(target) != set(self.labels):
            raise ValueError("missing or unexpected labels")
        mapping = dict(zip(self.labels, self.values, strict=True))
        return Vector(target, tuple(mapping[k] for k in target), self.unit, self.axis)


class Projection(TypedDict):
    coefficient: float
    scalar_projection: float
    projection: Vector
    residual: Vector


def _report(value: Fraction | Decimal, name: str) -> float:
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise ValueError(f"{name} outside reportable float range")
    return result

def projection(vector: Vector, direction: Vector) -> Projection:
    if not isinstance(vector,Vector) or not isinstance(direction,Vector):
        raise TypeError("expected Vector")
    if vector.axis!=direction.axis or direction.unit!="dimensionless":
        raise ValueError("expected matching axis and dimensionless direction")
    aligned=direction.align(vector.labels)
    x=tuple(map(Fraction,vector.values))
    d=tuple(map(Fraction,aligned.values))
    norm_squared=sum((v*v for v in d), Fraction(0))
    if not norm_squared:
        raise ValueError("zero direction")
    dot=sum((a*b for a,b in zip(x,d)), Fraction(0))
    coefficient=dot/norm_squared
    exact_projection=tuple(coefficient*v for v in d)
    exact_residual=tuple(a-b for a,b in zip(x,exact_projection))
    squared_scalar=dot*dot/norm_squared
    with localcontext(Context(prec=100,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        magnitude=(Decimal(squared_scalar.numerator)/Decimal(squared_scalar.denominator)).sqrt()
    # Unary minus on Decimal could round again in the caller's context.
    signed = magnitude.copy_negate() if dot < 0 else magnitude
    signed_length = _report(signed, "scalar projection")
    projected=Vector(vector.labels,tuple(_report(v,"projection component") for v in exact_projection),vector.unit,vector.axis)
    residual=Vector(vector.labels,tuple(_report(v,"residual component") for v in exact_residual),vector.unit,vector.axis)
    return {"coefficient":_report(coefficient,"projection coefficient"),"scalar_projection":signed_length,
            "projection":projected,"residual":residual}

def assessment() -> Assessment:
    exposure=Vector(("ALPHA","BETA","GAMMA"),(100,50,-20),"USD")
    direction=Vector(("GAMMA","ALPHA","BETA"),(0,1,1),"dimensionless")
    result=projection(exposure,direction)
    p=result["projection"]
    e=result["residual"]
    aligned=direction.align(exposure.labels)
    orthogonality=math.fsum(x*y for x,y in zip(e.values,aligned.values))
    energy_error=math.fsum(x*x for x in exposure.values)-math.fsum(x*x for x in p.values)-math.fsum(x*x for x in e.values)
    return {"projection_coefficient_USD":result["coefficient"],
            "signed_scalar_projection_USD":result["scalar_projection"],
            "projected_exposures_USD":dict(zip(p.labels,p.values)),
            "residual_exposures_USD":dict(zip(e.labels,e.values)),
            "residual_norm_USD":math.hypot(*e.values),
            "relative_residual_norm":math.hypot(*e.values)/math.hypot(*exposure.values),
            "residual_dot_direction":orthogonality,
            "pythagorean_squared_error":energy_error,
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
