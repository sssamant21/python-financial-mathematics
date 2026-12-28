"""Book 02 Section 14.4: tolerance-aware definiteness of symmetric 2x2 matrices."""
import json
from collections.abc import Iterable
from fractions import Fraction
from typing import TypedDict
from section_14_01 import Pair, eigenpairs_symmetric_2x2, finite


class Report(TypedDict):
    classification: str
    eigenvalues: Pair
    eigenvalue_signs: tuple[int, int]
    absolute_eigenvalue_tolerance: float
    determinant: float
    determinant_underflow: bool
    trace: float
    runtime_certified: bool


class Assessment(TypedDict):
    cases: dict[str, Report]
    independent_review_completed: bool


def positive_count(a: Fraction, b: Fraction, d: Fraction) -> int:
    """Count strictly positive roots of a real symmetric two-by-two matrix."""
    determinant = a*d - b*b
    if determinant < 0:
        return 1
    if a + d <= 0:
        return 0
    return 2 if determinant > 0 else 1


def classify(matrix: Iterable[Iterable[object]],
             absolute_eigenvalue_tolerance: float = 0.0) -> Report:
    tolerance = finite(absolute_eigenvalue_tolerance, "absolute eigenvalue tolerance")
    if tolerance < 0:
        raise ValueError("absolute eigenvalue tolerance must be nonnegative")
    try:
        rows = tuple(tuple(finite(v, "matrix entry") for v in row) for row in matrix)
    except TypeError as exc:
        raise TypeError("expected rows of numerical entries") from exc
    if len(rows) != 2 or any(len(row) != 2 for row in rows):
        raise ValueError("matrix must be 2x2")
    if rows[0][1] != rows[1][0]:
        raise ValueError("matrix must be exactly symmetric")
    eig = eigenpairs_symmetric_2x2(rows)
    values = eig["eigenvalues"]
    # Count roots strictly outside the closed zero band before rounding.
    a, b, d, t = map(Fraction, (rows[0][0], rows[0][1], rows[1][1], tolerance))
    above = positive_count(a-t, b, d-t)
    below = positive_count(-a-t, -b, -d-t)
    # Match the descending order of the reported eigenvalues.
    ordered = [1]*above + [0]*(2-above-below) + [-1]*below
    signs = (ordered[0], ordered[1])
    label = {
        (1, 1): "positive_definite",
        (1, 0): "positive_semidefinite",
        (1, -1): "indefinite",
        (0, 0): "numerically_zero",
        (0, -1): "negative_semidefinite",
        (-1, -1): "negative_definite",
    }[signs]
    return {"classification":label,"eigenvalues":values,
            "eigenvalue_signs":signs,
            "absolute_eigenvalue_tolerance":tolerance,
            "determinant":eig["determinant"],
            "determinant_underflow":eig["determinant_underflow"],
            "trace":eig["trace"],
            "runtime_certified":False}


def assessment() -> Assessment:
    cases={
        "positive_definite":((2,1),(1,2)),
        "positive_semidefinite":((1,1),(1,1)),
        "indefinite":((1,0),(0,-1)),
        "negative_definite":((-2,0),(0,-1)),
        "negative_semidefinite":((-1,0),(0,0)),
        "numerically_zero":((0,0),(0,0))
    }
    return {"cases":{name:classify(matrix) for name,matrix in cases.items()},
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
