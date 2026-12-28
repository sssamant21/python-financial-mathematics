"""Independent reference checks for Book 02 Section 14.10."""
import math
from collections.abc import Sequence
from section_14_04 import classify
from section_14_05 import cholesky_2x2
from section_14_06 import diagonal_exposure_svd
from section_14_10 import Assessment, assessment

def close(a: float | None, b: float) -> None:
    assert a is not None
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def vector(a: Sequence[float], b: Sequence[float]) -> None:
    assert len(a)==len(b)
    for actual,expected in zip(a,b):
        close(actual,expected)

def validate(a: Assessment) -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    for (x,y),value in zip(a["eigenvectors"],a["eigenvalues"],strict=True):
        close(math.hypot(x,y),1)
        vector((2*x+y,x+2*y),(value*x,value*y))
    assert a["cholesky_factor"][0][1] == 0
    assert a["exposure_matrix"] == ((4,0),(0,2),(0,0))
    assert a["rank_one_exposure_matrix"] == ((4,0),(0,0),(0,0))
    vector(a["exposure_lost_by_compression_at_solution"],(0,4,0))
    close(a["compression_exposure_error_norm"],4)
    close(a["compression_exposure_error_bound"],math.sqrt(32))
    assert a["compression_exposure_error_norm"] <= a["compression_exposure_error_bound"]
    vector(a["eigenvalues"],(3,1))
    close(a["eigen_reconstruction_error"],0)
    close(a["quadratic_value"],14)
    vector(a["quadratic_gradient"],(8,10))
    assert a["quadratic_hessian"]==((4.0,2.0),(2.0,4.0))
    close(a["matrix_a_determinant"],3)
    close(a["covariance_determinant"],0.0035)
    close(a["portfolio_variance"],0.0336)
    close(a["portfolio_volatility"],math.sqrt(0.0336))
    close(a["cholesky_factor"][0][0],0.2)
    close(a["cholesky_factor"][1][0],0.05)
    close(a["cholesky_factor"][1][1],math.sqrt(0.0875))
    close(a["cholesky_reconstruction_error"],0)
    vector(a["exposure_singular_values"],(4,2))
    assert a["exposure_rank"]==2
    close(a["exposure_condition_number"],2)
    vector(a["least_squares_positions"],(2,2))
    vector(a["least_squares_residual"],(0,0,5))
    close(a["least_squares_half_squared_residual"],12.5)
    close(a["rank_one_frobenius_error"],2)
    close(a["rank_one_retained_squared_energy_fraction"],0.8)
    assert not a["runtime_certified"]
    assert not a["independent_review_completed"]

def run() -> None:
    validate(assessment())
    for off, expected in ((1, "positive_semidefinite"), (2, "indefinite")):
        matrix = ((1, off), (off, 1))
        assert classify(matrix)["classification"] == expected
        try:
            cholesky_2x2(matrix)
        except ValueError as exc:
            assert "second pivot" in str(exc)
        else:
            raise AssertionError("non-SPD matrix accepted")
    near = diagonal_exposure_svd(4,1e-8,(8,1e-8,0))
    close(near["condition_number_full_column_rank"],4e8)
    vector(near["positions"],(2,1))
    cut = diagonal_exposure_svd(4,1e-8,(8,1e-8,0),1e-8)
    vector(cut["positions"],(2,0))
    assert cut["rank_at_tolerance"] == 1
    print("PASS: Section 14.10 independent reference checks")

if __name__=="__main__":
    run()
