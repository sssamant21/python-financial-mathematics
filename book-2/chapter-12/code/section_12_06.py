"""Book 02 Section 12.6: labeled 2x2 inverse and determinant teaching lab."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict

Pair = tuple[float, float]
Rows = tuple[Pair, Pair]
Labels = tuple[str, str]


class Match(TypedDict):
    quantities: dict[str, float]
    residual: dict[str, float]
    runtime_certified: bool


class Assessment(TypedDict):
    determinant: float
    inverse: Rows
    exposure_match: Match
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


def labels_checked(values: Sequence[str], name: str) -> Labels:
    _require_sequence(values)
    labels = tuple(values)
    if len(labels) != 2 or any(type(x) is not str or not x.strip() for x in labels):
        raise ValueError(f"{name}: exactly two nonempty labels required")
    if labels[0] == labels[1]:
        raise ValueError(f"{name}: duplicate labels")
    return labels[0], labels[1]


def _pair(values: Sequence[float]) -> Pair:
    _require_sequence(values)
    items = tuple(values)
    if len(items) != 2:
        raise ValueError("expected two entries")
    return finite(items[0], "entry"), finite(items[1], "entry")


@dataclass(frozen=True, init=False)
class Matrix2:
    row_labels: Labels
    column_labels: Labels
    rows: Rows
    unit: str

    def __init__(self, row_labels: Sequence[str], column_labels: Sequence[str],
                 rows: Sequence[Sequence[float]], unit: str) -> None:
        _require_sequence(rows)
        data = tuple(_pair(row) for row in rows)
        if len(data) != 2:
            raise ValueError("matrix must be 2x2")
        if type(unit) is not str or not unit.strip():
            raise ValueError("unit required")
        object.__setattr__(self, "row_labels", labels_checked(row_labels, "row labels"))
        object.__setattr__(self, "column_labels", labels_checked(column_labels, "column labels"))
        object.__setattr__(self, "rows", data)
        object.__setattr__(self, "unit", unit)


@dataclass(frozen=True, init=False)
class Vector2:
    labels: Labels
    values: Pair
    unit: str

    def __init__(self, labels: Sequence[str], values: Sequence[float], unit: str) -> None:
        if type(unit) is not str or not unit.strip():
            raise ValueError("unit required")
        object.__setattr__(self, "labels", labels_checked(labels, "vector labels"))
        object.__setattr__(self, "values", _pair(values))
        object.__setattr__(self, "unit", unit)

    def align(self, labels: Sequence[str]) -> "Vector2":
        target = labels_checked(labels, "target labels")
        if set(target) != set(self.labels):
            raise ValueError("target labels mismatch")
        lookup = dict(zip(self.labels, self.values, strict=True))
        return Vector2(target, tuple(lookup[x] for x in target), self.unit)


def _report(value: Fraction, name: str) -> float:
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise ValueError(f"{name} outside reportable float range")
    return result


def determinant(matrix: Matrix2) -> float:
    if not isinstance(matrix,Matrix2):
        raise TypeError("expected Matrix2")
    (a,b),(c,d)=tuple(tuple(map(Fraction,row)) for row in matrix.rows)
    return _report(a*d-b*c,"determinant")


def _parts(matrix: Matrix2, relative_tolerance: float) -> tuple[Fraction, Fraction, Fraction, Fraction, Fraction]:
    if not isinstance(matrix,Matrix2):
        raise TypeError("expected Matrix2")
    tol=finite(relative_tolerance,"relative tolerance")
    if not 0<tol<1:
        raise ValueError("relative tolerance must be between zero and one")
    (a,b),(c,d)=tuple(tuple(map(Fraction,row)) for row in matrix.rows)
    scale=max(abs(a),abs(b),abs(c),abs(d))
    det=a*d-b*c
    if det == 0:
        raise ValueError("singular matrix")
    if abs(det) <= Fraction(tol)*scale*scale:
        raise ValueError("nonzero determinant at or below the relative threshold")
    return a,b,c,d,det


def inverse(matrix: Matrix2, relative_tolerance: float = 1e-12) -> Matrix2:
    a,b,c,d,det=_parts(matrix,relative_tolerance)
    units = {"standardized_sensitivity": "inverse_standardized_sensitivity",
             "inverse_standardized_sensitivity": "standardized_sensitivity",
             "dimensionless": "dimensionless"}
    if matrix.unit not in units:
        raise ValueError("unsupported inverse unit")
    result=((_report(d/det,"inverse entry"),_report(-b/det,"inverse entry")),
            (_report(-c/det,"inverse entry"),_report(a/det,"inverse entry")))
    return Matrix2(matrix.column_labels,matrix.row_labels,result,units[matrix.unit])


def solve_exposures(matrix: Matrix2, target: Vector2, relative_tolerance: float = 1e-12) -> Match:
    if not isinstance(matrix,Matrix2) or not isinstance(target,Vector2):
        raise TypeError("expected Matrix2 and Vector2")
    if matrix.unit!="standardized_sensitivity" or target.unit!="standardized_exposure":
        raise ValueError("unit mismatch")
    rhs=target.align(matrix.row_labels)
    a,b,c,d,det=_parts(matrix,relative_tolerance)
    u,v=map(Fraction,rhs.values)
    quantities=(_report((u*d-b*v)/det,"quantity"),_report((a*v-u*c)/det,"quantity"))
    x,y=map(Fraction,quantities)
    residual={matrix.row_labels[0]:_report(u-a*x-b*y,"residual"),
              matrix.row_labels[1]:_report(v-c*x-d*y,"residual")}
    return {"quantities":dict(zip(matrix.column_labels,quantities)),
            "residual":residual,"runtime_certified":False}

def assessment() -> Assessment:
    a=Matrix2(("RATE","CREDIT"),("BOND_A","BOND_B"),
              ((2,1),(1,-1)),"standardized_sensitivity")
    target=Vector2(("CREDIT","RATE"),(1,5),"standardized_exposure")
    inv=inverse(a)
    return {"determinant":determinant(a),"inverse":inv.rows,
            "exposure_match":solve_exposures(a,target),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
