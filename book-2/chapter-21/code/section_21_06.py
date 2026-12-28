"""Two-weight analytic allocation example; educational use only."""

import math
from fractions import Fraction
from numbers import Real

from typing import TypedDict


class Diagnostics(TypedDict):
    equality_residual: float
    long_only_violation: float
    tolerance: float
    feasible: bool


class Allocation(TypedDict):
    weights: tuple[float, float]
    objective: float
    diagnostics: Diagnostics
    method: str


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


def diagnostics(w1: object, w2: object, tolerance: object = 1e-12) -> Diagnostics:
    w1, w2, tolerance = (
        finite(w1, "w1"),
        finite(w2, "w2"),
        finite(tolerance, "tolerance"),
    )
    if tolerance < 0:
        raise ValueError("tolerance must be nonnegative")
    residual = Fraction(w1) + Fraction(w2) - 1
    violation = max(0.0, -w1, -w2)
    try:
        displayed_residual = float(residual)
    except OverflowError as exc:
        raise OverflowError("residual exceeds float range") from exc
    return {
        "equality_residual": displayed_residual,
        "long_only_violation": violation,
        "tolerance": tolerance,
        "feasible": abs(residual) <= Fraction(tolerance) and violation <= tolerance,
    }


def objective(w1: object, w2: object, a: object, b: object) -> float:
    w1, w2, a, b = (
        finite(v, n) for v, n in ((w1, "w1"), (w2, "w2"), (a, "a"), (b, "b"))
    )
    d1, d2 = Fraction(w1) - Fraction(a), Fraction(w2) - Fraction(b)
    squared = d1 * d1 + d2 * d2
    try:
        value = float(squared)
    except OverflowError as exc:
        raise OverflowError("objective exceeds float range") from exc

    if squared and value == 0:
        raise OverflowError("positive objective underflows to zero")
    return value


def solve(a: object, b: object, tolerance: object = 1e-12) -> Allocation:
    a, b = finite(a, "a"), finite(b, "b")
    tolerance = finite(tolerance, "tolerance")
    if tolerance < 0:
        raise ValueError("tolerance must be nonnegative")
    # Clip the exact stationary point, then round each coordinate separately.
    stationary = (1 + Fraction(a) - Fraction(b)) / 2
    first = min(Fraction(1), max(Fraction(0), stationary))
    w1, w2 = float(first), float(1 - first)
    if (first > 0 and w1 == 0) or (first < 1 and w2 == 0):
        raise OverflowError("positive weight underflows to zero")
    return {
        "weights": (w1, w2),
        "objective": objective(w1, w2, a, b),
        "diagnostics": diagnostics(w1, w2, tolerance),
        "method": "analytic solution for two-weight quadratic",
    }


if __name__ == "__main__":
    print(solve(0.7, 0.2))
    print(
        "Feasible but nonoptimal:", diagnostics(0.5, 0.5), objective(0.5, 0.5, 0.7, 0.2)
    )
