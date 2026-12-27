"""Book 02 Section 14.2: symmetric 2x2 spectral decomposition."""
from fractions import Fraction
import json
import math
from collections.abc import Iterable
from typing import TypedDict
from section_14_01 import Pair, eigenpairs_symmetric_2x2, finite

Matrix = Iterable[Iterable[object]]


class Decomposition(TypedDict):
    eigenvalues: Pair
    eigenvectors: tuple[Pair, Pair]
    reconstructed_matrix: tuple[tuple[float, ...], ...]
    reconstruction_error_frobenius: float
    orthogonality_error_frobenius: float
    eigenpair_residual_norms: Pair
    trace: float
    determinant: float
    determinant_underflow: bool
    symmetrization_error_frobenius: float
    runtime_certified: bool


class Application(TypedDict):
    product: Pair
    quadratic_form: float


class Assessment(TypedDict):
    decomposition: Decomposition
    example: Application
    independent_review_completed: bool


def decompose(matrix: Matrix) -> Decomposition:
    # Materialize one-shot iterables once for both validation and diagnostics.
    try:
        rows=tuple(tuple(row) for row in matrix)
    except TypeError as exc:
        raise ValueError("matrix must be a 2x2 sequence") from exc
    pairs=eigenpairs_symmetric_2x2(rows)
    values=pairs["eigenvalues"]
    vectors=pairs["eigenvectors"]
    data=tuple(tuple(finite(value,"matrix entry") for value in row) for row in rows)
    b, c = data[0][1], data[1][0]
    off = float((Fraction(b) + Fraction(c)) / 2)
    reconstruction=tuple(tuple(math.fsum(
        values[k]*vectors[k][i]*vectors[k][j] for k in range(2))
        for j in range(2)) for i in range(2))
    error=math.hypot(*(data[i][j]-reconstruction[i][j]
                       for i in range(2) for j in range(2)))
    orthogonality=math.hypot(*(
        math.fsum(vectors[k][i]*vectors[l][i] for i in range(2))-
        (1.0 if k==l else 0.0)
        for k in range(2) for l in range(2)))
    return {"eigenvalues":values,"eigenvectors":vectors,
            "reconstructed_matrix":reconstruction,
            "reconstruction_error_frobenius":finite(error,"reconstruction error"),
            "orthogonality_error_frobenius":finite(orthogonality,"orthogonality error"),
            "eigenpair_residual_norms":pairs["eigenpair_residual_norms"],
            "trace":pairs["trace"],"determinant":pairs["determinant"],
            "determinant_underflow": pairs["determinant_underflow"],
            "symmetrization_error_frobenius": math.hypot(b-off, c-off),
            "runtime_certified":False}

def apply(matrix: Matrix, vector: Iterable[object]) -> Application:
    x=tuple(finite(v,"vector entry") for v in vector)
    if len(x)!=2:
        raise ValueError("vector must have length two")
    a=tuple(tuple(finite(v,"matrix entry") for v in row) for row in matrix)
    if len(a)!=2 or any(len(row)!=2 for row in a):
        raise ValueError("matrix must be 2x2")
    # Round the reported product and scalar independently on represented inputs.
    exact_x = tuple(map(Fraction, x))
    product = tuple(sum(Fraction(v)*w for v,w in zip(row,exact_x)) for row in a)
    scalar = sum(v*w for v,w in zip(exact_x,product))
    try:
        return {"product":(float(product[0]), float(product[1])), "quadratic_form":float(scalar)}
    except OverflowError as exc:
        raise ValueError("matrix application outside float range") from exc

def assessment() -> Assessment:
    matrix=((2,1),(1,2))
    return {"decomposition":decompose(matrix),"example":apply(matrix,(2,0)),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
