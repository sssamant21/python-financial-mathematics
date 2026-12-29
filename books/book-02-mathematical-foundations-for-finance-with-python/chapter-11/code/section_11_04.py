"""Book 02 Section 11.4: labeled vector norms and distances."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction
from decimal import Decimal, Context, localcontext, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow

from collections.abc import Sequence
from typing import TypedDict


class Assessment(TypedDict):
    deviation_USD: dict[str, float]
    invalid_positional_deviation_USD: tuple[float, ...]
    l1_distance_USD: float
    l2_distance_USD: float
    linf_distance_USD: float
    relative_l2_distance: float
    per_asset_limit_10000_USD_satisfied: bool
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


def _measure(values: Sequence[Fraction], kind: str) -> Fraction:
    # L2 is retained as squared magnitude until final reporting.
    if kind=="l1":
        return sum((abs(x) for x in values), Fraction(0))
    if kind=="l2":
        return sum((x*x for x in values), Fraction(0))
    if kind=="linf":
        return max(abs(x) for x in values)
    raise ValueError("kind must be l1, l2, or linf")

def _report(value: Fraction, kind: str) -> float:
    magnitude: Decimal | Fraction = value
    if kind=="l2":
        with localcontext(Context(prec=100,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
            magnitude=(Decimal(value.numerator)/Decimal(value.denominator)).sqrt()
    try:
        result=float(magnitude)
    except OverflowError as exc:
        raise ValueError("result outside float range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise ValueError("result outside reportable float range")
    return result

def norm(vector: Vector, kind: str = "l2") -> float:
    if not isinstance(vector,Vector):
        raise TypeError("expected Vector")
    return _report(_measure(tuple(map(Fraction,vector.values)),kind),kind)

def _delta(left: Vector, right: Vector) -> tuple[Fraction, ...]:
    if not isinstance(left,Vector) or not isinstance(right,Vector):
        raise TypeError("expected Vector")
    if left.axis!=right.axis or left.unit!=right.unit:
        raise ValueError("axis or unit mismatch")
    aligned=right.align(left.labels)
    return tuple(Fraction(x)-Fraction(y) for x,y in zip(left.values,aligned.values))

def difference(left: Vector, right: Vector) -> Vector:
    delta=_delta(left,right)
    return Vector(left.labels,tuple(_report(x,"l1") for x in delta),left.unit,left.axis)

def distance(left: Vector, right: Vector, kind: str = "l2") -> float:
    return _report(_measure(_delta(left,right),kind),kind)

def relative_distance(actual: Vector, benchmark: Vector, kind: str = "l2") -> float:
    delta=_delta(actual,benchmark)
    denominator=_measure(tuple(map(Fraction,benchmark.values)),kind)
    if denominator==0:
        raise ValueError("relative distance undefined for zero benchmark")
    return _report(_measure(delta,kind)/denominator,kind)

def within_component_limit(actual: Vector, benchmark: Vector, limit: float) -> bool:
    """Test the inclusive limit before rounding the aligned differences."""
    threshold = finite(limit, "limit")
    if threshold < 0:
        raise ValueError("limit must be nonnegative")
    return _measure(_delta(actual, benchmark), "linf") <= Fraction(threshold)


def assessment() -> Assessment:
    a=Vector(("ALPHA","BETA","GAMMA"),(100000,-20000,40000),"USD")
    b=Vector(("GAMMA","ALPHA","BETA"),(50000,90000,-10000),"USD")
    delta=difference(a,b)
    # Deliberate counterexample only. No risk decision uses these values.
    positional = tuple(x-y for x, y in zip(a.values, b.values, strict=True))
    return {"invalid_positional_deviation_USD": positional,
            "deviation_USD":dict(zip(delta.labels,delta.values)),
            "l1_distance_USD":distance(a,b,"l1"),
            "l2_distance_USD":distance(a,b,"l2"),
            "linf_distance_USD":distance(a,b,"linf"),
            "relative_l2_distance":relative_distance(a,b),
            "per_asset_limit_10000_USD_satisfied":within_component_limit(a, b, 10000),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
