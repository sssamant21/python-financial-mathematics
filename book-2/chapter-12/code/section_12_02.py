"""Book 02 Section 12.2: label-safe matrix multiplication and transformations."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict

Rows = tuple[tuple[float, ...], ...]


class Assessment(TypedDict):
    AB: Rows
    BA: Rows
    factor_exposures: dict[str, float]
    scenario_coordinates: dict[str, float]
    associative_path: dict[str, float]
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
class Matrix:
    row_labels: tuple[str, ...]
    column_labels: tuple[str, ...]
    rows: tuple[tuple[float, ...], ...]
    unit: str
    row_axis: str
    column_axis: str

    def __init__(self, row_labels: Sequence[str], column_labels: Sequence[str],
                 rows: Sequence[Sequence[float]], unit: str,
                 row_axis: str, column_axis: str) -> None:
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


def multiply(left: Matrix, right: Matrix) -> Matrix:
    if not isinstance(left,Matrix) or not isinstance(right,Matrix):
        raise TypeError("expected Matrix operands")
    if left.column_axis!=right.row_axis:
        raise ValueError("contracted axes differ")
    if left.unit!="dimensionless" or right.unit!="dimensionless":
        raise ValueError("this teaching product requires dimensionless matrices")
    if len(left.column_labels)!=len(right.row_labels) or set(left.column_labels)!=set(right.row_labels):
        raise ValueError("contracted labels differ")
    lookup={label:i for i,label in enumerate(right.row_labels)}
    order=[lookup[label] for label in left.column_labels]
    result=[]
    for row in left.rows:
        out=[]
        for j in range(right.shape[1]):
            exact=sum(Fraction(row[k])*Fraction(right.rows[order[k]][j]) for k in range(left.shape[1]))
            try:
                value=float(exact)
            except OverflowError as exc:
                raise ValueError("matrix product entry outside float range") from exc
            if not math.isfinite(value) or (exact and value==0):
                raise ValueError("matrix product entry outside reportable float range")
            out.append(value)
        result.append(tuple(out))
    return Matrix(left.row_labels,right.column_labels,tuple(result),"dimensionless",left.row_axis,right.column_axis)

def assessment() -> Assessment:
    # Both maps act on the same coordinate space, so either order is defined.
    ids = ("X", "Y")
    a = Matrix(ids, ids, ((1,2),(3,4)), "dimensionless", "coordinate", "coordinate")
    b = Matrix(ids, ids, ((2,0),(1,3)), "dimensionless", "coordinate", "coordinate")
    s=Matrix(("ALPHA","BETA","GAMMA"),("RATE","CREDIT"),
             ((2,1),(-1,3),(0,4)),"dimensionless","asset","factor")
    w=Matrix(("PORTFOLIO",),("GAMMA","ALPHA","BETA"),
             ((0.2,0.5,0.3),),"dimensionless","portfolio","asset")
    t=Matrix(("CREDIT","RATE"),("BASE","STRESS"),
             ((3,-1),(1,2)),"dimensionless","factor","scenario")
    factors=multiply(w,s)
    scenarios=multiply(factors,t)
    alternate=multiply(w,multiply(s,t))
    return {"AB":multiply(a,b).rows, "BA":multiply(b,a).rows,
            "factor_exposures":dict(zip(factors.column_labels,factors.rows[0])),
            "scenario_coordinates":dict(zip(scenarios.column_labels,scenarios.rows[0])),
            "associative_path":dict(zip(alternate.column_labels,alternate.rows[0])),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
