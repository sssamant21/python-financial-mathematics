"""Book 02 Section 14.9: quadratic exposure and decomposition capstone."""
import json
import math
from typing import TypedDict
from section_14_01 import Pair
from section_14_02 import decompose
from section_14_04 import classify
from section_14_05 import solve_2x2
from section_14_06 import Triple, diagonal_exposure_svd
from section_14_07 import Matrix, low_rank_diagonal_exposure


class Project(TypedDict):
    portfolio_weights: Pair
    exposure_target: Triple
    input_units: dict[str, str]
    covariance_matrix: tuple[Pair, Pair]
    covariance_eigenvalues: Pair
    covariance_eigenvectors: tuple[Pair, Pair]
    covariance_eigenpair_residual_norms: Pair
    covariance_spectral_reconstruction_error: float
    covariance_orthogonality_error: float
    weight_sum: float
    portfolio_variance: float
    portfolio_volatility: float
    variance_gradient: Pair
    covariance_determinant: float
    covariance_positive_definite: bool
    cholesky_factor: tuple[Pair, Pair]
    cholesky_forward_solution: Pair
    cholesky_reconstruction_error: float
    cholesky_recovered_weights: Pair
    cholesky_solve_residual_norm: float
    exposure_singular_values: Pair
    exposure_condition_number: float | None
    exposure_rank: int
    rank_tolerance: float
    least_squares_positions: Pair
    least_squares_residual: Triple
    least_squares_half_squared_residual: float
    rank_one_frobenius_error: float
    rank_one_spectral_error: float
    rank_one_retained_squared_energy_fraction: float | None
    exposure_matrix: Matrix
    rank_one_exposure_matrix: Matrix
    exposure_lost_by_compression_at_solution: Triple
    compression_exposure_error_norm: float
    compression_exposure_error_bound: float
    full_exposure: Triple
    compressed_exposure_at_solution: Triple
    compressed_target_residual: Triple
    compressed_target_residual_norm: float
    compressed_half_squared_residual: float
    runtime_certified: bool
    independent_review_completed: bool


def project() -> Project:
    covariance=((0.04,0.01),(0.01,0.09))
    weights=(0.6,0.4)
    cw = tuple(math.fsum(a*w for a,w in zip(row,weights,strict=True)) for row in covariance)
    variance = math.fsum(weights[i]*cw[i] for i in range(2))
    gate = classify(covariance)
    if gate["classification"] != "positive_definite":
        raise ValueError("positive definite covariance required")
    spectral = decompose(covariance)
    recovered = solve_2x2(covariance,cw)
    chol = recovered["factorization"]
    target = (8.,4.,5.)
    exposure = diagonal_exposure_svd(4,2,target)
    compression = low_rank_diagonal_exposure(4,2,1)
    if exposure["matrix"] != compression["original"]:
        raise ValueError("exposure maps disagree")
    positions=exposure["positions"]
    original=compression["original"]
    approximation=compression["approximation"]
    def apply(matrix: Matrix) -> Triple:
        def component(i: int) -> float:
            return math.fsum(matrix[i][j]*positions[j] for j in range(2))
        return component(0), component(1), component(2)

    full = apply(original)
    compressed = apply(approximation)
    lost = (full[0]-compressed[0], full[1]-compressed[1], full[2]-compressed[2])
    gap = (target[0]-compressed[0], target[1]-compressed[1], target[2]-compressed[2])
    return {
        "portfolio_weights":weights,
        "exposure_target":target,
        "full_exposure":full,
        "compressed_exposure_at_solution":compressed,
        "compressed_target_residual":gap,
        "compressed_target_residual_norm":math.hypot(*gap),
        "compressed_half_squared_residual":math.fsum(v*v for v in gap)/2,
        "exposure_rank":exposure["rank_at_tolerance"],
        "rank_tolerance":exposure["rank_tolerance"],
        "cholesky_forward_solution":recovered["forward_solution"],
        "input_units":{"covariance":"annualized_return_squared",
                       "weights":"dimensionless",
                       "exposure":"illustrative_factor_exposure"},
        "covariance_matrix":covariance,
        "covariance_eigenvalues":spectral["eigenvalues"],
        "covariance_eigenvectors":spectral["eigenvectors"],
        "covariance_eigenpair_residual_norms":spectral["eigenpair_residual_norms"],
        "covariance_spectral_reconstruction_error":spectral["reconstruction_error_frobenius"],
        "covariance_orthogonality_error":spectral["orthogonality_error_frobenius"],
        "weight_sum":math.fsum(weights),
        "portfolio_variance":variance,
        "portfolio_volatility":math.sqrt(variance),
        "variance_gradient":(2*cw[0],2*cw[1]),
        "covariance_determinant":gate["determinant"],
        "covariance_positive_definite":gate["classification"] == "positive_definite",
        "cholesky_factor":chol["factor"],
        "cholesky_reconstruction_error":chol["reconstruction_error_frobenius"],
        "cholesky_recovered_weights":recovered["solution"],
        "cholesky_solve_residual_norm":recovered["solve_residual_norm"],
        "exposure_singular_values":exposure["singular_values"],
        "exposure_condition_number":exposure["condition_number_full_column_rank"],
        "least_squares_positions":positions,
        "least_squares_residual":exposure["signed_residual"],
        "least_squares_half_squared_residual":exposure["half_squared_residual"],
        "rank_one_frobenius_error":compression["frobenius_error"],
        "rank_one_spectral_error":compression["spectral_error"],
        "rank_one_retained_squared_energy_fraction":
            compression["retained_squared_energy_fraction"],
        "exposure_matrix":original,
        "rank_one_exposure_matrix":approximation,
        "exposure_lost_by_compression_at_solution":lost,
        "compression_exposure_error_norm":math.hypot(*lost),
        "compression_exposure_error_bound":compression["spectral_error"]*math.hypot(*positions),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(project(),indent=2,allow_nan=False))
