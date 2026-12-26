"""Section 12.4: labeled Gaussian elimination with partial pivoting."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict


class Solution(TypedDict):
    solution: dict[str, float]
    residual: dict[str, float]
    relative_residual_inf: float
    runtime_certified: bool


class Assessment(TypedDict):
    financial_match: Solution
    zero_pivot_case: Solution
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

    def __init__(self, labels: Sequence[str], values: Sequence[float], unit: str) -> None:
        keys = _labels(labels)
        _require_sequence(values)
        components = tuple(finite(v, "vector component") for v in values)
        if len(keys) != len(components):
            raise ValueError("vector shape mismatch")
        if type(unit) is not str or not unit.strip():
            raise ValueError("unit required")
        object.__setattr__(self, "labels", keys)
        object.__setattr__(self, "values", components)
        object.__setattr__(self, "unit", unit)

    def align(self, labels: Sequence[str]) -> "Vector":
        target = _labels(labels)
        if set(target) != set(self.labels):
            raise ValueError("equation labels mismatch")
        lookup = dict(zip(self.labels, self.values, strict=True))
        return Vector(target, tuple(lookup[k] for k in target), self.unit)


@dataclass(frozen=True, init=False)
class Matrix:
    equation_labels: tuple[str, ...]
    unknown_labels: tuple[str, ...]
    rows: tuple[tuple[float, ...], ...]
    unit: str

    def __init__(self, equation_labels: Sequence[str], unknown_labels: Sequence[str],
                 rows: Sequence[Sequence[float]], unit: str) -> None:
        equations, unknowns = _labels(equation_labels), _labels(unknown_labels)
        _require_sequence(rows)
        data = []
        for row in rows:
            _require_sequence(row)
            data.append(tuple(finite(x, "matrix entry") for x in row))
        if len(data) != len(equations) or any(len(row) != len(unknowns) for row in data):
            raise ValueError("ragged or mismatched coefficient matrix")
        if type(unit) is not str or not unit.strip():
            raise ValueError("unit required")
        object.__setattr__(self, "equation_labels", equations)
        object.__setattr__(self, "unknown_labels", unknowns)
        object.__setattr__(self, "rows", tuple(data))
        object.__setattr__(self, "unit", unit)


def solve(matrix: Matrix, target: Vector, pivot_tolerance: float = 1e-12) -> Solution:
    if not isinstance(matrix,Matrix) or not isinstance(target,Vector):
        raise TypeError("expected Matrix and Vector")
    if matrix.unit!="standardized_sensitivity" or target.unit!="standardized_exposure":
        raise ValueError("unit mismatch")
    tolerance=finite(pivot_tolerance,"pivot tolerance")
    if tolerance<=0:
        raise ValueError("pivot tolerance must be positive")
    n=len(matrix.unknown_labels)
    if n!=len(matrix.equation_labels):
        raise ValueError("square system required")
    rhs=target.align(matrix.equation_labels)
    a=[list(map(Fraction,row)) for row in matrix.rows]
    b=list(map(Fraction,rhs.values))
    scale=max(abs(v) for row in a for v in row)
    if scale==0:
        raise ValueError("singular matrix")
    threshold=Fraction(tolerance)*scale
    for k in range(n):
        pivot=max(range(k,n),key=lambda i:abs(a[i][k]))
        if a[pivot][k] == 0:
            raise ValueError("singular matrix: zero pivot after row search")
        if abs(a[pivot][k]) <= threshold:
            raise ValueError("nonzero pivot at or below the relative threshold")
        if pivot!=k:
            a[k],a[pivot]=a[pivot],a[k]
            b[k],b[pivot]=b[pivot],b[k]
        for i in range(k+1,n):
            multiplier=a[i][k]/a[k][k]
            a[i][k]=Fraction(0)
            for j in range(k+1,n):
                a[i][j]-=multiplier*a[k][j]
            b[i]-=multiplier*b[k]
    exact_x=[Fraction(0)]*n
    for i in range(n-1,-1,-1):
        exact_x[i]=(b[i]-sum(a[i][j]*exact_x[j] for j in range(i+1,n)))/a[i][i]

    def report(value: Fraction, name: str) -> float:
        try:
            result=float(value)
        except OverflowError as exc:
            raise ValueError(f"{name} outside float range") from exc
        if not math.isfinite(result) or (value and result==0):
            raise ValueError(f"{name} outside reportable float range")
        return result

    x=[report(v,"solution component") for v in exact_x]
    represented_x=list(map(Fraction,x))
    residual_exact=[Fraction(rhs.values[i])-sum(Fraction(matrix.rows[i][j])*represented_x[j] for j in range(n)) for i in range(n)]
    matrix_norm=max(sum(abs(Fraction(v)) for v in row) for row in matrix.rows)
    x_norm=max(map(abs,represented_x))
    rhs_norm=max(abs(Fraction(v)) for v in rhs.values)
    denominator=matrix_norm*x_norm+rhs_norm
    relative=report(max(map(abs,residual_exact))/denominator if denominator else Fraction(),"relative residual")
    residual=[report(v,"residual") for v in residual_exact]
    return {"solution":dict(zip(matrix.unknown_labels,x)),
            "residual":dict(zip(matrix.equation_labels,residual)),
            "relative_residual_inf":relative,
            "runtime_certified":False}

def assessment() -> Assessment:
    a=Matrix(("RATE","CREDIT"),("BOND_A","BOND_B"),
             ((2,1),(1,-1)),"standardized_sensitivity")
    b=Vector(("CREDIT","RATE"),(1,5),"standardized_exposure")
    zero_pivot=Matrix(("E1","E2"),("X","Y"),((0,1),(2,3)),"standardized_sensitivity")
    rhs=Vector(("E1","E2"),(1,5),"standardized_exposure")
    return {"financial_match":solve(a,b),"zero_pivot_case":solve(zero_pivot,rhs),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
