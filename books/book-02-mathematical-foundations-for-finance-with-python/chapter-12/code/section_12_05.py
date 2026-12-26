"""Section 12.5: classify existence of solutions using numerical rank."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict


class RankReport(TypedDict):
    rank_A: int
    rank_augmented: int
    unknown_count: int
    free_variables: int | None
    classification: str
    relative_tolerance: float
    rank_scaling: str
    numerical_rank_warning: str
    runtime_certified: bool


class Assessment(TypedDict):
    unique: RankReport
    redundant_consistent: RankReport
    redundant_inconsistent: RankReport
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


def column_scaled(rows: Sequence[Sequence[float]]) -> tuple[tuple[Fraction, ...], ...]:
    """Normalize each nonzero column by its maximum absolute entry."""
    exact=tuple(tuple(map(Fraction,row)) for row in rows)
    scales=tuple(max(abs(row[j]) for row in exact) for j in range(len(exact[0])))
    return tuple(tuple(value/scale if scale else Fraction(0)
                       for value,scale in zip(row,scales)) for row in exact)

def echelon_rank(rows: Sequence[Sequence[Fraction]], absolute_threshold: float) -> int:
    a=[list(row) for row in rows]
    threshold=Fraction(absolute_threshold)
    m=len(a)
    n=len(a[0])
    pivot_row=0
    for j in range(n):
        if pivot_row==m:
            break
        chosen=max(range(pivot_row,m),key=lambda i:abs(a[i][j]))
        if abs(a[chosen][j])<=threshold:
            continue
        a[pivot_row],a[chosen]=a[chosen],a[pivot_row]
        for i in range(pivot_row+1,m):
            factor=a[i][j]/a[pivot_row][j]
            a[i][j]=Fraction(0)
            for k in range(j+1,n):
                a[i][k]-=factor*a[pivot_row][k]
        pivot_row+=1
    return pivot_row

def classify(matrix: Matrix, target: Vector, relative_tolerance: float = 1e-12) -> RankReport:
    if not isinstance(matrix,Matrix) or not isinstance(target,Vector):
        raise TypeError("expected Matrix and Vector")
    if matrix.unit!="standardized_sensitivity" or target.unit!="standardized_exposure":
        raise ValueError("unit mismatch")
    tol=finite(relative_tolerance,"relative tolerance")
    if not 0<tol<1:
        raise ValueError("relative tolerance must be between zero and one")
    b=target.align(matrix.equation_labels)
    augmented=tuple(row+(b.values[i],) for i,row in enumerate(matrix.rows))
    # A's normalized columns are identical in both arrays, independent of b.
    rank_a=echelon_rank(column_scaled(matrix.rows),tol)
    rank_aug=echelon_rank(column_scaled(augmented),tol)
    n=len(matrix.unknown_labels)
    if rank_a<rank_aug:
        status="no_solution"
        free=None
    elif rank_a==n:
        status="unique"
        free=0
    else:
        status="infinitely_many"
        free=n-rank_a
    return {"rank_A":rank_a,"rank_augmented":rank_aug,"unknown_count":n,
            "free_variables":free,"classification":status,
            "relative_tolerance":tol,
            "rank_scaling":"nonzero columns normalized by maximum absolute entry",
            "numerical_rank_warning":"Tolerance-dependent estimate; not an SVD rank certification",
            "runtime_certified":False}

def assessment() -> Assessment:
    unique=Matrix(("RATE","CREDIT"),("HEDGE_A","HEDGE_B"),
                  ((2,1),(1,-1)),"standardized_sensitivity")
    redundant=Matrix(("RATE","CREDIT"),("HEDGE_A","HEDGE_B"),
                     ((1,2),(2,4)),"standardized_sensitivity")
    return {"unique":classify(unique,Vector(("CREDIT","RATE"),(1,5),"standardized_exposure")),
            "redundant_consistent":classify(redundant,Vector(("RATE","CREDIT"),(3,6),"standardized_exposure")),
            "redundant_inconsistent":classify(redundant,Vector(("CREDIT","RATE"),(7,3),"standardized_exposure")),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
