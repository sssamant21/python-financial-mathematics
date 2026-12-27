"""Book 02 Section 14.8: explicit decomposition validation reference cases."""
import json
import math
from collections.abc import Iterable, Sequence
from typing import TypedDict
from section_14_01 import Pair, eigenpairs_symmetric_2x2, finite as finite
from section_14_05 import solve_2x2
from section_14_06 import diagonal_exposure_svd
from section_14_07 import low_rank_diagonal_exposure

Matrix = Iterable[Iterable[object]]
IDENTITY = ((1., 0.), (0., 1.))
SCALE_FLOOR = 1e-15


class Assessment(TypedDict):
    eigen_reconstruction_error: float
    eigen_orthogonality_error: float
    eigenpair_max_residual: float
    cholesky_reconstruction_error: float
    cholesky_solve_residual: float
    cholesky_structure_valid: bool
    svd_reconstruction_error: float
    svd_left_orthogonality_error: float
    svd_right_orthogonality_error: float
    svd_triplet_max_residual: float
    svd_values_consistent: bool
    svd_singular_values: Pair
    svd_condition_number: float | None
    low_rank_frobenius_error: float
    low_rank_spectral_error: float
    low_rank_retained_squared_energy_fraction: float | None
    low_rank_expected_matrix_error: float
    relative_errors: dict[str, float]
    scale_floor: float
    calculation_source: str
    runtime_certified: bool
    independent_review_completed: bool


def frobenius_error(matrix: Matrix, reconstruction: Matrix) -> float:
    try:
        rows=tuple(tuple(finite(v,"matrix entry") for v in row) for row in matrix)
        approx=tuple(tuple(finite(v,"reconstruction entry") for v in row)
                     for row in reconstruction)
    except TypeError as exc:
        raise ValueError("matrices must be sequences") from exc
    if not rows or not rows[0] or any(len(row)!=len(rows[0]) for row in rows):
        raise ValueError("matrix must be nonempty and rectangular")
    if len(rows)!=len(approx) or any(len(a)!=len(b) for a,b in zip(rows,approx)):
        raise ValueError("matrix dimensions must match")
    # hypot scales its inputs to avoid intermediate overflow in squaring.
    return finite(math.hypot(*(a-b for row_a,row_b in zip(rows,approx)
                               for a,b in zip(row_a,row_b))),"Frobenius error")

def orthogonality(vectors: Sequence[Sequence[float]]) -> float:
    # Each tuple is a column. Compare the column Gram matrix with I.
    gram = tuple(tuple(math.fsum(x*y for x,y in zip(u,v,strict=True))
                       for v in vectors) for u in vectors)
    return frobenius_error(IDENTITY, gram)


def assessment() -> Assessment:
    eigen_input = ((2.,1.),(1.,2.))
    pairs = eigenpairs_symmetric_2x2(eigen_input)
    q, values = pairs["eigenvectors"], pairs["eigenvalues"]
    reconstructed = tuple(tuple(math.fsum(w*v[i]*v[j] for w,v in zip(values,q,strict=True))
                                for j in range(2)) for i in range(2))
    eigen_error = frobenius_error(eigen_input, reconstructed)
    eigen_residual = max(math.hypot(*(math.fsum(row[j]*v[j] for j in range(2))-w*v[i]
                                      for i,row in enumerate(eigen_input)))
                         for w,v in zip(values,q,strict=True))

    chol_input = ((4.,2.),(2.,3.))
    solved = solve_2x2(chol_input,(6,5))
    lower = solved["factorization"]["factor"]
    chol_rebuilt = tuple(tuple(math.fsum(lower[i][k]*lower[j][k] for k in range(2))
                               for j in range(2)) for i in range(2))
    chol_error = frobenius_error(chol_input, chol_rebuilt)
    x,y = solved["solution"]
    solve_error = math.hypot(math.fsum((4*x,2*y,-6)), math.fsum((2*x,3*y,-5)))

    # Compare against the fixed input, independently of the helper's matrix field.
    source = ((3.,0.),(0.,2.),(0.,0.))
    svd = diagonal_exposure_svd(3,2,(6,4,5))
    left, right = svd["left_singular_directions"], svd["right_singular_directions"]
    weights = svd["singular_values_factor_order"]
    terms = tuple(zip(weights,left,right,strict=True))
    rebuilt = tuple(tuple(math.fsum(s*u[i]*v[j] for s,u,v in terms)
                          for j in range(2)) for i in range(3))
    svd_error = frobenius_error(source, rebuilt)
    triplets = []
    for s,u,v in terms:
        triplets.append(math.hypot(*(math.fsum(source[i][j]*v[j] for j in range(2))-s*u[i]
                                     for i in range(3))))
        triplets.append(math.hypot(*(math.fsum(source[i][j]*u[i] for i in range(3))-s*v[j]
                                     for j in range(2))))

    low = low_rank_diagonal_exposure(4,2,1)
    approx = low["approximation"]
    original = ((4.,0.),(0.,2.),(0.,0.))
    low_error = frobenius_error(original, approx)
    # The spectral norm is the square root of the largest eigenvalue of R^T R.
    r = tuple((a-c,b-d) for (a,b),(c,d) in zip(original,approx,strict=True))
    aa = math.fsum(a*a for a,b in r)
    bb = math.fsum(b*b for a,b in r)
    ab = math.fsum(a*b for a,b in r)
    spectral = math.sqrt((aa+bb+math.hypot(aa-bb,2*ab))/2)
    return {
        "eigen_reconstruction_error": eigen_error,
        "eigen_orthogonality_error": orthogonality(q),
        "eigenpair_max_residual": eigen_residual,
        "cholesky_reconstruction_error": chol_error,
        "cholesky_solve_residual": solve_error,
        "cholesky_structure_valid": lower[0][1] == 0 and lower[0][0] > 0 and lower[1][1] > 0,
        "svd_reconstruction_error": svd_error,
        "svd_left_orthogonality_error": orthogonality(left),
        "svd_right_orthogonality_error": orthogonality(right),
        "svd_triplet_max_residual": max(triplets),
        "svd_values_consistent": (svd["matrix"] == source and min(weights) >= 0
                                  and tuple(sorted(weights,reverse=True)) == svd["singular_values"]),
        "svd_singular_values": svd["singular_values"],
        "svd_condition_number": svd["condition_number_full_column_rank"],
        "low_rank_frobenius_error": low_error,
        "low_rank_spectral_error": spectral,
        "low_rank_expected_matrix_error": frobenius_error(((4,0),(0,0),(0,0)),approx),
        "low_rank_retained_squared_energy_fraction": low["retained_squared_energy_fraction"],
        "scale_floor": SCALE_FLOOR,
        "relative_errors": {
            "eigen": eigen_error/max(math.sqrt(10),SCALE_FLOOR),
            "cholesky": chol_error/max(math.sqrt(33),SCALE_FLOOR),
            "svd": svd_error/max(math.sqrt(13),SCALE_FLOOR),
            "low_rank": low_error/max(math.sqrt(20),SCALE_FLOOR),
        },
        "calculation_source": "computed_teaching_helpers",
        "runtime_certified": False,
        "independent_review_completed": False,
    }


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
