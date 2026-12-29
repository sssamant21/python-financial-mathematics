"""Book 02 Section 13.3. Exact row reduction for small labeled matrices."""
import json
from collections.abc import Mapping, Sequence
from fractions import Fraction
from typing import TypedDict

from section_13_02 import (
    Rows, achieved as _achieved, checked_labels,
    finite as finite, matrix_checked as matrix_checked, pivot_basis,
)


labels = checked_labels


class Spaces(TypedDict):
    rank: int
    nullity: int
    numerical_rank: int
    numerical_nullity: int
    relative_tolerance: float
    column_space_basis_instruments: list[str]
    null_space_basis: list[dict[str, float]]
    exact_null_space_basis: list[dict[str, str]]
    runtime_certified: bool


class Assessment(TypedDict):
    spaces: Spaces
    allocation_one: dict[str, float]
    allocation_two: dict[str, float]
    rank_one: Spaces
    attainable_3_6: bool
    attainable_3_7: bool
    independent_review_completed: bool


def _reduce(matrix: Rows) -> tuple[list[list[Fraction]], list[int]]:
    work = [list(map(Fraction, row)) for row in matrix]
    pivots: list[int] = []
    for j in range(len(work[0])):
        k = len(pivots)
        if k == len(work):
            break
        p = max(range(k, len(work)), key=lambda i: abs(work[i][j]))
        divisor = work[p][j]
        if not divisor:
            continue
        work[k], work[p] = work[p], work[k]
        work[k] = [x / divisor for x in work[k]]
        for i, row in enumerate(work):
            if i != k and row[j]:
                work[i] = [x - row[j]*y for x, y in zip(row, work[k], strict=True)]
        pivots.append(j)
    return work, pivots


def rref(rows: Rows, factors: Sequence[str], instruments: Sequence[str],
         tolerance: float = 1e-12) -> tuple[list[list[Fraction]], list[int]]:
    """Return exact RREF. The legacy tolerance only applies to estimates in analyze."""
    if not 0 < finite(tolerance, "tolerance") < 1:
        raise ValueError("invalid tolerance")
    return _reduce(matrix_checked(rows, factors, instruments))


def _rounded(x: Fraction) -> float:
    try:
        value = float(x)
    except OverflowError as exc:
        raise ValueError("basis coefficient outside float range") from exc
    if x and not value:
        raise ValueError("basis coefficient underflow")
    return value


def analyze(rows: Rows, factors: Sequence[str], instruments: Sequence[str],
            tolerance: float = 1e-12) -> Spaces:
    keys = labels(factors, "factors")
    names = labels(instruments, "instruments")
    matrix = matrix_checked(rows, keys, names)
    estimate = pivot_basis(matrix, keys, names, tolerance)
    reduced, pivots = rref(matrix, keys, names, tolerance)
    exact = []
    rounded = []
    for j in range(len(names)):
        if j in pivots:
            continue
        # Set the j-th free variable to one and the other free variables to zero.
        vector = dict.fromkeys(names, Fraction(0))
        vector[names[j]] = Fraction(1)
        for i, p in enumerate(pivots):
            vector[names[p]] = -reduced[i][j]
        exact.append({key: str(x) for key, x in vector.items()})
        rounded.append({key: _rounded(x) for key, x in vector.items()})
    return {
        "rank": len(pivots), "nullity": len(exact),
        "numerical_rank": estimate["numerical_rank"],
        "numerical_nullity": len(names) - estimate["numerical_rank"],
        "relative_tolerance": estimate["relative_tolerance"],
        "column_space_basis_instruments": [names[j] for j in pivots],
        "null_space_basis": rounded, "exact_null_space_basis": exact,
        "runtime_certified": False,
    }


def attainable(rows: Rows, factors: Sequence[str], instruments: Sequence[str],
               target: Mapping[str, float]) -> bool:
    keys = labels(factors, "factors")
    matrix = matrix_checked(rows, keys, instruments)
    if not isinstance(target, Mapping) or set(target) != set(keys):
        raise ValueError("factor labels mismatch")
    augmented = [(*row, finite(target[key], "target"))
                 for row, key in zip(matrix, keys, strict=True)]
    # A pivot in the final column represents a contradiction.
    return len(matrix[0]) not in _reduce(augmented)[1]


def achieved(rows: Rows, factors: Sequence[str], instruments: Sequence[str],
             positions: Mapping[str, float]) -> dict[str, float]:
    return _achieved(rows, factors, instruments, positions)


def assessment() -> Assessment:
    factors=("RATE","CREDIT")
    instruments=("BOND_A","BOND_B","BOND_C")
    rows=((2,1,4),(1,-1,2))
    first={"BOND_A":2,"BOND_B":1,"BOND_C":0}
    second={"BOND_A":0,"BOND_B":1,"BOND_C":1}
    return {"spaces":analyze(rows,factors,instruments),
            "allocation_one":achieved(rows,factors,instruments,first),
            "allocation_two":achieved(rows,factors,instruments,second),
            "rank_one":analyze(((1,2),(2,4)),factors,("HEDGE_A","HEDGE_B")),
            "attainable_3_6":attainable(((1,2),(2,4)),factors,("A","B"),{"RATE":3,"CREDIT":6}),
            "attainable_3_7":attainable(((1,2),(2,4)),factors,("A","B"),{"RATE":3,"CREDIT":7}),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
