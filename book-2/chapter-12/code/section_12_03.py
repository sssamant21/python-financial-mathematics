"""Section 12.3: transpose, identity, diagonal and labeled multiplication."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict

Rows = tuple[tuple[float, ...], ...]


class Assessment(TypedDict):
    transpose_shape: tuple[int, int]
    weighted_rows: dict[str, tuple[float, ...]]
    factor_labels: tuple[str, ...]
    factor_exposures: dict[str, float]
    direct_exposures: dict[str, float]
    scaled_factors: dict[str, tuple[float, ...]]
    identity_preserves_matrix: bool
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


def transpose(a: Matrix) -> Matrix:
    if not isinstance(a, Matrix):
        raise TypeError("expected Matrix")
    return Matrix(a.column_labels, a.row_labels, tuple(zip(*a.rows, strict=True)),
                  a.unit, a.column_axis, a.row_axis)


def identity(labels: Sequence[str], axis: str) -> Matrix:
    keys = _labels(labels)
    return diagonal(keys, (1.0,) * len(keys), axis)


def diagonal(labels: Sequence[str], values: Sequence[float], axis: str) -> Matrix:
    keys = _labels(labels)
    _require_sequence(values)
    entries = tuple(finite(x, "diagonal entry") for x in values)
    if len(keys) != len(entries):
        raise ValueError("diagonal length mismatch")
    rows = tuple(tuple(v if i == j else 0.0 for j in range(len(keys)))
                 for i, v in enumerate(entries))
    return Matrix(keys, keys, rows, "dimensionless", axis, axis)


def multiply(a: Matrix, b: Matrix) -> Matrix:
    if not isinstance(a,Matrix) or not isinstance(b,Matrix):
        raise TypeError("expected matrices")
    if a.column_axis!=b.row_axis or len(a.column_labels)!=len(b.row_labels) or set(a.column_labels)!=set(b.row_labels):
        raise ValueError("contracted axis or labels mismatch")
    if a.unit!="dimensionless" or b.unit!="dimensionless":
        raise ValueError("this lab expects dimensionless matrices")
    order={label:i for i,label in enumerate(b.row_labels)}
    data=[]
    for row in a.rows:
        out=[]
        for j in range(b.shape[1]):
            exact=sum(Fraction(row[k])*Fraction(b.rows[order[label]][j]) for k,label in enumerate(a.column_labels))
            try:
                value=float(exact)
            except OverflowError as exc:
                raise ValueError("matrix entry outside float range") from exc
            if not math.isfinite(value) or (exact and value==0):
                raise ValueError("matrix entry outside reportable float range")
            out.append(value)
        data.append(tuple(out))
    return Matrix(a.row_labels,b.column_labels,tuple(data),"dimensionless",a.row_axis,b.column_axis)

def assessment() -> Assessment:
    s=Matrix(("ALPHA","BETA","GAMMA"),("RATE","CREDIT"),((2,1),(-1,3),(0,4)),"dimensionless","asset","factor")
    labels = ("GAMMA", "ALPHA", "BETA")
    weights = (0.2, 0.5, 0.3)
    d = diagonal(labels, weights, "asset")
    w = Matrix(("P",), labels, (weights,), "dimensionless", "portfolio", "asset")
    direct = multiply(w, s)
    scaled = multiply(s, diagonal(s.column_labels, (10, 100), "factor"))
    weighted=multiply(d,s)
    ordered={name:weighted.rows[i] for i,name in enumerate(weighted.row_labels)}
    totals={name:finite(math.fsum(ordered[asset][j] for asset in s.row_labels),"factor total") for j,name in enumerate(s.column_labels)}
    return {"transpose_shape":transpose(s).shape,
            "weighted_rows":ordered,
            "factor_labels":s.column_labels,
            "direct_exposures":dict(zip(direct.column_labels, direct.rows[0], strict=True)),
            "scaled_factors":dict(zip(scaled.row_labels, scaled.rows, strict=True)),
            "factor_exposures":totals,
            "identity_preserves_matrix":multiply(identity(s.row_labels,"asset"),s)==s,
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
