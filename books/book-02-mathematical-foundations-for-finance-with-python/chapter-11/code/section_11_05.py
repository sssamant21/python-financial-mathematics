"""Section 11.5: label-safe cosine similarity, angles, orthogonality."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction
from decimal import Decimal, Context, localcontext, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow

from collections.abc import Sequence
from typing import TypedDict


class Assessment(TypedDict):
    orthogonality_tolerance: float
    cosine_orthogonal: float
    angle_orthogonal_degrees: float
    is_orthogonal: bool
    angle_positive_rescale_degrees: float
    angle_rescaled_pair_degrees: float
    angle_opposite_degrees: float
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
                 unit: str, axis: str = "factor") -> None:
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


def _geometry(left: Vector, right: Vector) -> tuple[Fraction, Fraction]:
    if not isinstance(left,Vector) or not isinstance(right,Vector):
        raise TypeError("expected Vector")
    if left.unit!=right.unit or left.axis!=right.axis:
        raise ValueError("unit or axis mismatch")
    aligned=right.align(left.labels)
    x=tuple(map(Fraction,left.values))
    y=tuple(map(Fraction,aligned.values))
    xx=sum((v*v for v in x), Fraction(0))
    yy=sum((v*v for v in y), Fraction(0))
    if not xx or not yy:
        raise ValueError("angle undefined for zero vector")
    dot=sum((a*b for a,b in zip(x,y)), Fraction(0))
    return dot,xx*yy

def _root_ratio(value: Fraction) -> Decimal:
    with localcontext(Context(prec=100,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        return (Decimal(value.numerator)/Decimal(value.denominator)).sqrt()

def cosine(left: Vector, right: Vector) -> float:
    dot,product=_geometry(left,right)
    magnitude=float(_root_ratio(dot*dot/product))
    if dot and magnitude==0:
        raise ValueError("nonzero cosine outside reportable float range")
    return -magnitude if dot<0 else magnitude

def angle_degrees(left: Vector, right: Vector) -> float:
    dot,product=_geometry(left,right)
    gram=product-dot*dot
    if not gram:
        return 0.0 if dot>0 else 180.0
    if not dot:
        return 90.0
    if gram>dot*dot:
        cotangent=float(_root_ratio(dot*dot/gram))
        return math.degrees(math.atan2(1,cotangent if dot>0 else -cotangent))
    ratio=_root_ratio(gram/(dot*dot))
    if ratio<Decimal("1e-150"):
        # atan(r) = r + O(r^3); convert to degrees before float
        # rounding so representable subnormal degree results survive.
        with localcontext(Context(prec=100,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
            degrees=float(ratio*Decimal.from_float(math.degrees(1)))
        if dot>0 and degrees==0:
            raise ValueError("nonzero angle outside reportable float range")
        return degrees if dot>0 else 180.0-degrees
    return math.degrees(math.atan2(float(ratio),1 if dot>0 else -1))

def orthogonal(left: Vector, right: Vector, tolerance: float = 1e-12) -> bool:
    """Test directions by absolute cosine. Zero vectors have no direction."""
    tolerance=finite(tolerance,"tolerance")
    if not 0<=tolerance<=1:
        raise ValueError("tolerance must be between 0 and 1")
    dot,product=_geometry(left,right)
    return dot*dot<=Fraction(tolerance)**2*product

def assessment() -> Assessment:
    first=Vector(("RATE","CREDIT"),(2,1),"normalized_exposure")
    second=Vector(("CREDIT","RATE"),(-2,1),"normalized_exposure")
    same=Vector(first.labels,(4,2),"normalized_exposure")
    opposite=Vector(first.labels,(-2,-1),"normalized_exposure")
    tolerance=1e-12
    return {"orthogonality_tolerance":tolerance,
            "cosine_orthogonal":cosine(first,second),
            "angle_orthogonal_degrees":angle_degrees(first,second),
            "is_orthogonal":orthogonal(first,second,tolerance),
            "angle_positive_rescale_degrees":angle_degrees(first,same),
            "angle_rescaled_pair_degrees":angle_degrees(same,second),
            "angle_opposite_degrees":angle_degrees(first,opposite),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
