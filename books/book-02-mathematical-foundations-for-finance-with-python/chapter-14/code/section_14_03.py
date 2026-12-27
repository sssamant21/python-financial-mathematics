"""Book 02 Section 14.3: symmetric two-factor quadratic forms."""
from fractions import Fraction
import json
import math
from collections.abc import Iterable
from typing import TypedDict

Pair = tuple[float, float]


class Report(TypedDict):
    quadratic_value: float
    polynomial_value: float
    matrix_vector_product: Pair
    gradient: Pair
    hessian: tuple[Pair, Pair]
    runtime_certified: bool


class Assessment(TypedDict):
    reference: Report
    scaled: Report
    independent_review_completed: bool


def finite(value: object, name: str) -> float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result


def quadratic_form(matrix: Iterable[Iterable[object]], vector: Iterable[object]) -> Report:
    try:
        rows=tuple(tuple(row) for row in matrix)
        x=tuple(vector)
    except TypeError as exc:
        raise ValueError("matrix and vector must be sequences") from exc
    if len(rows)!=2 or any(len(row)!=2 for row in rows):
        raise ValueError("matrix must be 2x2")
    if len(x)!=2:
        raise ValueError("vector must have length two")
    first, upper = (finite(v, "matrix entry") for v in rows[0])
    lower, last = (finite(v, "matrix entry") for v in rows[1])
    if upper != lower:
        raise ValueError("matrix must be exactly symmetric for this educational lab")
    # Evaluate on represented inputs, rounding only the reported fields.
    a, b, d = map(Fraction, (first, upper, last))
    x1, x2 = (Fraction(finite(v, "vector entry")) for v in x)
    ax = (a*x1 + b*x2, b*x1 + d*x2)

    def rounded(value: Fraction) -> float:
        try:
            return float(value)
        except OverflowError as exc:
            raise ValueError("quadratic report outside float range") from exc
    value = rounded(x1*ax[0]+x2*ax[1])
    polynomial = rounded(a*x1*x1+2*b*x1*x2+d*x2*x2)
    gradient = (rounded(2*ax[0]), rounded(2*ax[1]))
    hessian = ((rounded(2*a),rounded(2*b)),(rounded(2*b),rounded(2*d)))
    product = (rounded(ax[0]), rounded(ax[1]))
    return {"quadratic_value":value,"polynomial_value":polynomial,
            "matrix_vector_product":product,"gradient":gradient,"hessian":hessian,
            "runtime_certified":False}


def assessment() -> Assessment:
    return {"reference":quadratic_form(((2,1),(1,2)),(2,1)),
            "scaled":quadratic_form(((2,1),(1,2)),(4,2)),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
