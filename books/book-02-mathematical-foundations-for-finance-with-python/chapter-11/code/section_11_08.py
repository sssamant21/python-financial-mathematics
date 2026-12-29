"""Section 11.8: safe shapes, broadcasting and financial alignment."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict


class Assessment(TypedDict):
    market_value_USD: float
    portfolio_returns: dict[str, float]
    broadcast_4x3_and_3: tuple[int, ...]
    broadcast_3x1_and_3: tuple[int, ...]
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


def labels_checked(items: Sequence[str]) -> tuple[str, ...]:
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
        keys = labels_checked(labels)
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
        target = labels_checked(labels)
        if set(target) != set(self.labels):
            raise ValueError("missing or unexpected labels")
        mapping = dict(zip(self.labels, self.values, strict=True))
        return Vector(target, tuple(mapping[k] for k in target), self.unit, self.axis)


@dataclass(frozen=True, init=False)
class Matrix:
    row_labels: tuple[str, ...]
    column_labels: tuple[str, ...]
    rows: tuple[tuple[float, ...], ...]
    unit: str
    row_axis: str
    column_axis: str

    def __init__(self, row_labels: Sequence[str], column_labels: Sequence[str],
                 rows: Sequence[Sequence[float]], unit: str,
                 row_axis: str = "date", column_axis: str = "asset") -> None:
        dates = labels_checked(row_labels)
        assets = labels_checked(column_labels)
        _require_sequence(rows)
        snapshot = []
        for row in rows:
            _require_sequence(row)
            snapshot.append(tuple(finite(v, "matrix component") for v in row))
        if len(snapshot) != len(dates) or any(len(row) != len(assets) for row in snapshot):
            raise ValueError("matrix shape mismatch")
        for field in (unit, row_axis, column_axis):
            if type(field) is not str or not field.strip():
                raise ValueError("nonempty unit and axis names required")
        object.__setattr__(self, "row_labels", dates)
        object.__setattr__(self, "column_labels", assets)
        object.__setattr__(self, "rows", tuple(snapshot))
        object.__setattr__(self, "unit", unit)
        object.__setattr__(self, "row_axis", row_axis)
        object.__setattr__(self, "column_axis", column_axis)


def broadcast_shape(left: Sequence[int], right: Sequence[int]) -> tuple[int, ...]:
    _require_sequence(left)
    _require_sequence(right)
    left=tuple(left)
    right=tuple(right)
    for dim in left+right:
        if type(dim) is not int or dim<0:
            raise ValueError("shape dimensions must be nonnegative integers")
    result=[]
    for a,b in zip(reversed(left),reversed(right)):
        if a!=b and a!=1 and b!=1:
            raise ValueError("incompatible broadcast dimensions")
        result.append(b if a==1 else a)
    longer=left if len(left)>len(right) else right
    result.extend(reversed(longer[:abs(len(left)-len(right))]))
    return tuple(reversed(result))

def _report(value: Fraction, name: str) -> float:
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise ValueError(f"{name} outside reportable float range")
    return result

def _dot(left: Sequence[float], right: Sequence[float]) -> Fraction:
    return sum((Fraction(a)*Fraction(b) for a,b in zip(left,right,strict=True)), Fraction(0))

def market_value(prices: Vector, holdings: Vector) -> float:
    if not isinstance(prices,Vector) or not isinstance(holdings,Vector):
        raise TypeError("expected vectors")
    if prices.axis != "asset" or holdings.axis != "asset":
        raise ValueError("expected asset axes")
    if prices.unit!="USD/share" or holdings.unit!="shares":
        raise ValueError("price/holdings unit mismatch")
    aligned=holdings.align(prices.labels)
    return _report(_dot(prices.values,aligned.values),"market value")

def portfolio_returns(matrix: Matrix, weights: Vector) -> dict[str, float]:
    if not isinstance(matrix,Matrix) or not isinstance(weights,Vector):
        raise TypeError("expected Matrix and Vector")
    if (matrix.row_axis, matrix.column_axis, weights.axis) != ("date", "asset", "asset"):
        raise ValueError("expected dates by assets and asset weights")
    if matrix.unit!="simple_return" or weights.unit!="weight":
        raise ValueError("return/weight unit mismatch")
    aligned=weights.align(matrix.column_labels)
    total = sum((Fraction(w) for w in aligned.values), Fraction(0))
    if abs(total-1)>Fraction(1e-12)*max(abs(total),Fraction(1)):
        raise ValueError("weights must sum to one")
    values=tuple(_report(_dot(row,aligned.values),"portfolio return") for row in matrix.rows)
    return dict(zip(matrix.row_labels,values))

def assessment() -> Assessment:
    prices=Vector(("ALPHA","BETA","GAMMA"),(100,50,25),"USD/share")
    holdings=Vector(("GAMMA","ALPHA","BETA"),(10,2,4),"shares")
    returns=Matrix(("DAY1","DAY2"),("GAMMA","ALPHA","BETA"),
                   ((0.03,0.01,-0.02),(-0.01,0.02,0.01)),"simple_return")
    weights=Vector(("ALPHA","BETA","GAMMA"),(0.5,0.3,0.2),"weight")
    return {"market_value_USD":market_value(prices,holdings),
            "portfolio_returns":portfolio_returns(returns,weights),
            "broadcast_4x3_and_3":broadcast_shape((4,3),(3,)),
            "broadcast_3x1_and_3":broadcast_shape((3,1),(3,)),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
