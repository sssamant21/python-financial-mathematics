"""Book 02 Section 13.2: independent columns, basis, and dimension."""
import json
import math

from collections.abc import Mapping, Sequence
from fractions import Fraction
from typing import TypedDict

Rows = Sequence[Sequence[float]]


class Basis(TypedDict):
    rank: int
    dimension: int
    basis_instruments: list[str]
    redundant_instruments: list[str]
    numerical_rank: int
    relative_tolerance: float
    runtime_certified: bool


class Assessment(TypedDict):
    basis: Basis
    allocation_one: dict[str, float]
    allocation_two: dict[str, float]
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


def checked_labels(items: Sequence[str], name: str, expected: int | None = None) -> tuple[str, ...]:
    _require_sequence(items)
    result=tuple(items)
    if not result or any(type(x) is not str or not x.strip() for x in result):
        raise ValueError(f"{name}: nonempty string labels required")
    if len(set(result))!=len(result):
        raise ValueError(f"{name}: duplicate labels")
    if expected is not None and len(result)!=expected:
        raise ValueError(f"{name}: incorrect length")
    return result

def matrix_checked(rows: Rows, factors: Sequence[str],
                   instruments: Sequence[str]) -> tuple[tuple[float, ...], ...]:
    _require_sequence(rows)
    keys = checked_labels(factors, "factors")
    names = checked_labels(instruments, "instruments")
    data = []
    for row in rows:
        _require_sequence(row)
        data.append(tuple(finite(x, "sensitivity") for x in row))
    if len(data) != len(keys) or any(len(row) != len(names) for row in data):
        raise ValueError("matrix shape mismatch")
    return tuple(data)


def _pivots(rows: Rows, cutoff: Fraction) -> list[int]:
    work = [list(map(Fraction, row)) for row in rows]
    m, n = len(work), len(work[0])
    pivots: list[int] = []
    for col in range(n):
        k = len(pivots)
        if k == m:
            break
        pivot = max(range(k, m), key=lambda i: abs(work[i][col]))
        if abs(work[pivot][col]) <= cutoff:
            continue
        work[k], work[pivot] = work[pivot], work[k]
        for i in range(k+1, m):
            multiplier = work[i][col] / work[k][col]
            work[i][col] = Fraction(0)
            for j in range(col+1, n):
                work[i][j] -= multiplier * work[k][j]
        pivots.append(col)
    return pivots


def pivot_basis(rows: Rows, factors: Sequence[str], instruments: Sequence[str],
                relative_tolerance: float = 1e-12) -> Basis:
    names = checked_labels(instruments, "instruments")
    a = matrix_checked(rows, factors, names)
    tol = finite(relative_tolerance, "relative tolerance")
    if not 0 < tol < 1:
        raise ValueError("relative tolerance must be between zero and one")
    scale = max(abs(x) for row in a for x in row)
    pivots = _pivots(a, Fraction(0))
    estimate = _pivots(a, Fraction(tol) * Fraction(scale))
    return {"rank": len(pivots), "dimension": len(pivots),
            "basis_instruments": [names[j] for j in pivots],
            "redundant_instruments": [name for j,name in enumerate(names) if j not in pivots],
            "numerical_rank": len(estimate), "relative_tolerance": tol,
            "runtime_certified": False}


def achieved(rows: Rows, factors: Sequence[str], instruments: Sequence[str],
             quantities: Mapping[str, float]) -> dict[str, float]:
    keys = checked_labels(factors, "factors")
    names = checked_labels(instruments, "instruments")
    a = matrix_checked(rows, keys, names)
    if not isinstance(quantities, Mapping) or set(quantities) != set(names):
        raise ValueError("instrument labels mismatch")
    x = tuple(Fraction(finite(quantities[name], "quantity")) for name in names)
    result = {}
    for key, row in zip(keys, a, strict=True):
        total = sum((Fraction(v)*q for v,q in zip(row,x,strict=True)), Fraction())
        try:
            value = float(total)
        except OverflowError as exc:
            raise ValueError("exposure outside float range") from exc
        if not math.isfinite(value) or (total and value == 0):
            raise ValueError("exposure not reportable")
        result[key] = value
    return result


def assessment() -> Assessment:
    factors=("RATE","CREDIT")
    instruments=("BOND_A","BOND_B","BOND_C")
    rows=((2,1,4),(1,-1,2))
    first={"BOND_A":2,"BOND_B":1,"BOND_C":0}
    second={"BOND_A":1,"BOND_B":1,"BOND_C":0.5}
    return {"basis":pivot_basis(rows,factors,instruments),
            "allocation_one":achieved(rows,factors,instruments,first),
            "allocation_two":achieved(rows,factors,instruments,second),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
