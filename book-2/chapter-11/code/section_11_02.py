"""Section 11.2: label-safe vector addition and scalar multiplication."""
from dataclasses import dataclass
from fractions import Fraction
import json
import math

from collections.abc import Sequence
from typing import TypedDict


class Assessment(TypedDict):
    desk_a_labels: tuple[str, ...]
    desk_b_source_labels: tuple[str, ...]
    combined_exposure_USD: dict[str, float]
    signed_total_USD: float
    gross_total_USD: float
    gross_before_desk_netting_USD: float
    incorrect_positional_exposures_USD: tuple[float, ...]
    stressed_exposure_USD: dict[str, float]
    distributive_residual_max_USD: float
    runtime_certified: bool
    independent_review_completed: bool


def finite(x: float, name: str) -> float:
    if type(x) not in (int,float):
        raise TypeError(f"{name} must be numeric (bool excluded)")
    try:
        v=float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} out of range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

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


def compatible(left: Vector, right: Vector) -> Vector:
    if not isinstance(left,Vector) or not isinstance(right,Vector):
        raise TypeError("expected Vector operands")
    if left.unit!=right.unit or left.axis!=right.axis:
        raise ValueError("unit or axis mismatch")
    return right.align(left.labels)

def add(left: Vector, right: Vector) -> Vector:
    aligned=compatible(left,right)
    return Vector(left.labels,tuple(finite(a+b,"sum") for a,b in zip(left.values,aligned.values)),left.unit,left.axis)

def _component_report(exact: Fraction) -> float:
    try:
        value=float(exact)
    except OverflowError as exc:
        raise ValueError("component outside float range") from exc
    if not math.isfinite(value) or (exact and value==0):
        raise ValueError("component outside reportable float range")
    return value

def scale(value: Vector, scalar: float) -> Vector:
    if not isinstance(value,Vector):
        raise TypeError("expected Vector")
    k=finite(scalar,"scalar")
    return Vector(value.labels,tuple(_component_report(Fraction(k)*Fraction(x)) for x in value.values),value.unit,value.axis)

def subtract(left: Vector, right: Vector) -> Vector:
    return add(left,scale(right,-1))

def linear_combination(a: float, left: Vector, b: float, right: Vector) -> Vector:
    aligned=compatible(left,right)
    alpha = Fraction(finite(a, "left scalar"))
    beta = Fraction(finite(b, "right scalar"))
    values=tuple(_component_report(alpha*Fraction(x)+beta*Fraction(y))
                 for x,y in zip(left.values,aligned.values))
    return Vector(left.labels,values,left.unit,left.axis)

def assessment() -> Assessment:
    desk_a=Vector(("ALPHA","BETA","GAMMA"),(100000,-20000,40000),"USD")
    desk_b=Vector(("GAMMA","ALPHA","BETA"),(-10000,50000,30000),"USD")
    total=add(desk_a,desk_b)
    incorrect=tuple(a+b for a,b in zip(desk_a.values,desk_b.values))
    stressed=scale(total,1.1)
    distributed=add(scale(desk_a,1.1),scale(desk_b,1.1))
    return {"desk_a_labels":desk_a.labels,"desk_b_source_labels":desk_b.labels,
            "combined_exposure_USD":dict(zip(total.labels,total.values)),
            "signed_total_USD":math.fsum(total.values),
            "gross_total_USD":math.fsum(abs(v) for v in total.values),
            "gross_before_desk_netting_USD":math.fsum(
                abs(v) for desk in (desk_a, desk_b) for v in desk.values),
            "incorrect_positional_exposures_USD":incorrect,
            "stressed_exposure_USD":dict(zip(stressed.labels,stressed.values)),
            "distributive_residual_max_USD":max(abs(a-b) for a,b in zip(stressed.values,distributed.values)),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
