"""Book 02 Section 12.1: labeled matrices and financial factor exposures."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict


class Assessment(TypedDict):
    matrix_shape: tuple[int, int]
    factor_exposures: dict[str, float]
    runtime_certified: bool
    independent_review_completed: bool


def finite(x: float, name: str) -> float:
    if type(x) not in (int,float):
        raise TypeError(f"{name} must be numeric (bool excluded)")
    try:
        value=float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value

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
                 row_axis: str = "asset", column_axis: str = "factor") -> None:
        r, c = _labels(row_labels), _labels(column_labels)
        _require_sequence(rows)
        data = []
        for row in rows:
            _require_sequence(row)
            data.append(tuple(finite(v, "matrix entry") for v in row))
        if len(data) != len(r) or any(len(row) != len(c) for row in data):
            raise ValueError("ragged or mismatched matrix shape")
        if any(type(k) is not str or not k.strip() for k in (unit, row_axis, column_axis)):
            raise ValueError("matrix unit and axis names required")
        object.__setattr__(self, "row_labels", r)
        object.__setattr__(self, "column_labels", c)
        object.__setattr__(self, "rows", tuple(data))
        object.__setattr__(self, "unit", unit)
        object.__setattr__(self, "row_axis", row_axis)
        object.__setattr__(self, "column_axis", column_axis)

    @property
    def shape(self) -> tuple[int, int]:
        return (len(self.row_labels), len(self.column_labels))


def aggregate_factors(weights: Vector, sensitivities: Matrix,
                      expected_factors: Sequence[str] | None = None) -> Vector:
    if not isinstance(weights,Vector) or not isinstance(sensitivities,Matrix):
        raise TypeError("expected Vector and Matrix")
    if weights.unit!="weight" or sensitivities.unit!="standardized_sensitivity":
        raise ValueError("unit mismatch")
    if (weights.axis, sensitivities.row_axis, sensitivities.column_axis) != ("asset", "asset", "factor"):
        raise ValueError("expected asset weights and an asset-by-factor matrix")
    if expected_factors is not None and set(_labels(expected_factors)) != set(sensitivities.column_labels):
        raise ValueError("missing or unexpected factors")
    w=weights.align(sensitivities.row_labels)
    results=[]
    for j in range(sensitivities.shape[1]):
        exact=sum(Fraction(w.values[i])*Fraction(sensitivities.rows[i][j])
                  for i in range(sensitivities.shape[0]))
        try:
            value=float(exact)
        except OverflowError as exc:
            raise ValueError("factor exposure outside float range") from exc
        if not math.isfinite(value) or (exact and value==0):
            raise ValueError("factor exposure outside reportable float range")
        results.append(value)
    return Vector(sensitivities.column_labels,tuple(results),"standardized_exposure","factor")

def assessment() -> Assessment:
    S=Matrix(("ALPHA","BETA","GAMMA"),("RATE","CREDIT"),
             ((2,1),(-1,3),(0,4)),"standardized_sensitivity")
    w=Vector(("GAMMA","ALPHA","BETA"),(0.2,0.5,0.3),"weight")
    exposure=aggregate_factors(w,S,expected_factors=("RATE","CREDIT"))
    return {"matrix_shape":S.shape,"factor_exposures":dict(zip(exposure.labels,exposure.values)),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
