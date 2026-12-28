"""Illustrative 2x2 replication solver, not a general-purpose solver."""

import math
from fractions import Fraction
from numbers import Real

from collections.abc import Sequence
from typing import TypedDict


class SolveResult(TypedDict):
    solution: tuple[float, float]
    residual: tuple[float, float]
    normalized_determinant: float
    screening_threshold: float


def finite(x: object, name: str) -> float:
    if isinstance(x, bool) or not isinstance(x, Real):
        raise TypeError(f"{name} must be real, excluding bool")
    try:
        value = float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} exceeds float range") from exc
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    if value == 0 and x != 0:
        raise ValueError(f"{name} underflows to zero")
    return value


def solve_2x2(
    matrix: Sequence[Sequence[object]],
    target: Sequence[object],
    *,
    threshold: object = 1e-12,
) -> SolveResult:
    if (
        not isinstance(matrix, Sequence)
        or not isinstance(target, Sequence)
        or any(not isinstance(row, Sequence) for row in matrix)
    ):
        raise TypeError("matrix, rows and target must be ordered sequences")
    if len(matrix) != 2 or any(len(row) != 2 for row in matrix) or len(target) != 2:
        raise ValueError("expected a 2x2 matrix and a two-element target")
    a, b = (Fraction(finite(x, "coefficient")) for x in matrix[0])
    c, d = (Fraction(finite(x, "coefficient")) for x in matrix[1])
    y, z = (Fraction(finite(x, "target")) for x in target)
    tol = finite(threshold, "threshold")
    if tol < 0:
        raise ValueError("threshold must be nonnegative")
    # Work exactly on the represented floats; round only reported results.
    scale = max(abs(a), abs(b), abs(c), abs(d))
    if scale == 0:
        raise ValueError("zero matrix is singular")
    det = a * d - b * c
    screen = det / scale**2
    if abs(screen) <= Fraction(tol):
        raise ValueError("singular or below screening threshold")
    u, v = (y * d - b * z) / det, (a * z - y * c) / det
    try:
        x1, x2 = float(u), float(v)
    except OverflowError as exc:
        raise OverflowError("solution exceeds float range") from exc
    if (u and x1 == 0) or (v and x2 == 0):
        raise OverflowError("nonzero holding underflows to zero")
    h1, h2 = Fraction(x1), Fraction(x2)
    try:
        residual = (float(a * h1 + b * h2 - y), float(c * h1 + d * h2 - z))
    except OverflowError as exc:
        raise OverflowError("residual exceeds float range") from exc
    return {
        "solution": (x1, x2),
        "residual": residual,
        "normalized_determinant": float(screen),
        "screening_threshold": tol,
    }


if __name__ == "__main__":
    print(solve_2x2([[1, 1], [1, 2]], [3, 5]))
