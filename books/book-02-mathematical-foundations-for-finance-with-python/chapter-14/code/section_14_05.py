"""Book 02 Section 14.5: standard-library 2x2 Cholesky and triangular solves."""
import json
import math
from collections.abc import Iterable
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from typing import TypedDict
from section_14_01 import Pair, finite as finite

Matrix = Iterable[Iterable[object]]


class Factorization(TypedDict):
    factor: tuple[Pair, Pair]
    reconstructed_matrix: tuple[Pair, Pair]
    reconstruction_error_frobenius: float
    determinant_from_factor: float
    determinant_underflow: bool
    runtime_certified: bool


class Solution(TypedDict):
    solution: Pair
    forward_solution: Pair
    solve_residual_norm: float
    factorization: Factorization


class Assessment(TypedDict):
    reference: Solution
    independent_review_completed: bool


def _rounded(value: Fraction, name: str, allow_zero: bool = False) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if value and not result and not allow_zero:
        raise ValueError(f"nonzero {name} rounds to zero")
    return result


def _root(value: Fraction, name: str) -> float:
    # The square may underflow or overflow even when its root is representable.
    with localcontext(Context(prec=80)):
        root = (Decimal(value.numerator) / Decimal(value.denominator)).sqrt()
    result = finite(float(root), name)
    if value and not result:
        raise ValueError(f"nonzero {name} rounds to zero")
    return result


def _entries(matrix: Matrix) -> tuple[Fraction, Fraction, Fraction]:
    try:
        rows = tuple(tuple(row) for row in matrix)
    except TypeError as exc:
        raise ValueError("matrix must be a 2x2 sequence") from exc
    if len(rows) != 2 or any(len(row) != 2 for row in rows):
        raise ValueError("matrix must be 2x2")
    a, b, c, d = (Fraction(finite(v, "matrix entry")) for row in rows for v in row)
    if b != c:
        raise ValueError("matrix must be exactly symmetric")
    return a, b, d


def _factor(a: Fraction, b: Fraction, d: Fraction) -> tuple[Factorization, Fraction]:
    if a <= 0:
        raise ValueError("matrix must be positive definite: first pivot")
    pivot = d - b*b/a
    if pivot <= 0:
        raise ValueError("matrix must be positive definite: second pivot")
    l11 = _root(a, "first diagonal")
    l21 = math.copysign(_root(b*b/a, "lower off-diagonal"), float(b))
    l22 = _root(pivot, "second diagonal")
    u, v, w = map(Fraction, (l11, l21, l22))
    top = _rounded(u*u, "reconstruction", True)
    off = _rounded(u*v, "reconstruction", True)
    bottom = _rounded(v*v + w*w, "reconstruction", True)
    error = math.hypot(float(a)-top, float(b)-off, float(b)-off, float(d)-bottom)
    det = _rounded((u*w)**2, "determinant", True)
    report: Factorization = {
        "factor": ((l11, 0.0), (l21, l22)),
        "reconstructed_matrix": ((top, off), (off, bottom)),
        "reconstruction_error_frobenius": finite(error, "reconstruction error"),
        "determinant_from_factor": det,
        "determinant_underflow": det == 0,
        "runtime_certified": False,
    }
    return report, pivot


def cholesky_2x2(matrix: Matrix) -> Factorization:
    return _factor(*_entries(matrix))[0]


def solve_2x2(matrix: Matrix, rhs: Iterable[object]) -> Solution:
    a, b, d = _entries(matrix)
    result, pivot = _factor(a, b, d)
    try:
        vector = tuple(rhs)
    except TypeError as exc:
        raise ValueError("rhs must have two entries") from exc
    if len(vector) != 2:
        raise ValueError("rhs must have two entries")
    r, s = (Fraction(finite(v, "rhs entry")) for v in vector)
    # L = T sqrt(D), where T has unit diagonal and D = diag(a, pivot).
    # Forward solve T z = rhs, then y = D^(-1/2) z.
    multiplier = b/a
    z = s - multiplier*r
    y0 = math.copysign(_root(r*r/a, "forward solve"), float(r))
    y1 = math.copysign(_root(z*z/pivot, "forward solve"), -1 if z < 0 else 1)
    # Backward solve T^T x = D^(-1) z before rounding either component.
    second = z/pivot
    x1 = _rounded(second, "backward solve")
    x0 = _rounded(r/a - multiplier*second, "backward solve")
    # Check the actually returned pair against the original represented data.
    u, v = Fraction(x0), Fraction(x1)
    norm = _root((a*u + b*v - r)**2 + (b*u + d*v - s)**2, "solve residual norm")
    return {"solution": (x0, x1), "forward_solution": (y0, y1),
            "solve_residual_norm": norm, "factorization": result}


def assessment() -> Assessment:
    return {"reference": solve_2x2(((4, 2), (2, 3)), (6, 5)),
            "independent_review_completed": False}


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
