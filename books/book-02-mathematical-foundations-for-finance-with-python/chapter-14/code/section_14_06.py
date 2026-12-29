"""Section 14.6: analytic SVD of a nonnegative diagonal-column 3x2 map."""
import json
from collections.abc import Iterable
from fractions import Fraction
from typing import TypedDict
from section_14_01 import Pair, finite as finite

Triple = tuple[float, float, float]


class Report(TypedDict):
    matrix: tuple[Pair, Pair, Pair]
    reconstructed_matrix: tuple[Pair, Pair, Pair]
    singular_values: Pair
    singular_values_factor_order: Pair
    left_singular_directions: tuple[Triple, Triple]
    right_singular_directions: tuple[Pair, Pair]
    rank_at_tolerance: int
    rank_tolerance: float
    positions: Pair
    achieved_exposure: Triple
    signed_residual: Triple
    half_squared_residual: float
    objective_underflow: bool
    condition_number_full_column_rank: float | None
    runtime_certified: bool


class Assessment(TypedDict):
    reference: Report
    rank_deficient: Report
    independent_review_completed: bool


def _rounded(value: Fraction, name: str, allow_zero: bool = False) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if value and not result and not allow_zero:
        raise ValueError(f"nonzero {name} rounds to zero")
    return result


def diagonal_exposure_svd(first: float, second: float, target: Iterable[object],
                          rank_tolerance: float = 0.0) -> Report:
    """Keep directions and positions in input order, even when second > first."""
    first = finite(first, "first exposure")
    second = finite(second, "second exposure")
    tolerance = finite(rank_tolerance, "rank tolerance")
    if first < 0 or second < 0:
        raise ValueError("exposure magnitudes must be nonnegative")
    if tolerance < 0:
        raise ValueError("rank tolerance must be nonnegative")
    try:
        entries = tuple(target)
    except TypeError as exc:
        raise ValueError("target must have three components") from exc
    if len(entries) != 3:
        raise ValueError("target must have three components")
    b = tuple(Fraction(finite(v, "target component")) for v in entries)
    weights = (first, second)
    high, low = max(weights), min(weights)
    left = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0))
    right = ((1.0, 0.0), (0.0, 1.0))

    def row(i: int) -> Pair:
        def entry(j: int) -> float:
            return sum(weights[k]*left[k][i]*right[k][j] for k in range(2))
        return entry(0), entry(1)

    def position(i: int) -> float:
        if weights[i] <= tolerance:
            return 0.0
        return _rounded(b[i] / Fraction(weights[i]), "position")

    x = (position(0), position(1))
    # Evaluate at the returned positions before rounding any exposure.
    ax = (Fraction(first)*Fraction(x[0]), Fraction(second)*Fraction(x[1]), Fraction(0))
    residual = tuple(b[i]-ax[i] for i in range(3))
    loss = sum((r*r for r in residual), Fraction(0))/2
    objective = _rounded(loss, "objective", allow_zero=True)
    return {
        "matrix": ((first, 0.0), (0.0, second), (0.0, 0.0)),
        "reconstructed_matrix": (row(0), row(1), row(2)),
        "singular_values": (high, low),
        "singular_values_factor_order": weights,
        "left_singular_directions": left,
        "right_singular_directions": right,
        "rank_at_tolerance": sum(s > tolerance for s in weights),
        "rank_tolerance": tolerance,
        "positions": x,
        "achieved_exposure": (_rounded(ax[0], "exposure"), _rounded(ax[1], "exposure"), 0.0),
        "signed_residual": (_rounded(residual[0], "residual"), _rounded(residual[1], "residual"),
                            float(residual[2])),
        "half_squared_residual": objective,
        "objective_underflow": bool(loss) and objective == 0,
        "condition_number_full_column_rank": finite(high/low, "condition number") if low else None,
        "runtime_certified": False,
    }


def assessment() -> Assessment:
    return {"reference": diagonal_exposure_svd(3, 2, (6, 4, 5)),
            "rank_deficient": diagonal_exposure_svd(3, 0, (6, 4, 5)),
            "independent_review_completed": False}


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
