"""Independent checks for Book 02 Section 14.8."""
import math
from collections.abc import Callable
from typing import ParamSpec
from section_14_08 import Assessment
from section_14_08 import assessment,frobenius_error

P = ParamSpec("P")


def close(a: float | None, b: float) -> None:
    assert a is not None
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)


def validate(a: Assessment) -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    assert a["cholesky_structure_valid"] and a["svd_values_consistent"]
    assert a["scale_floor"] == 1e-15
    for error in (a["eigen_reconstruction_error"], a["eigen_orthogonality_error"],
                  a["eigenpair_max_residual"], a["cholesky_reconstruction_error"],
                  a["cholesky_solve_residual"], a["svd_reconstruction_error"],
                  a["svd_left_orthogonality_error"], a["svd_right_orthogonality_error"],
                  a["svd_triplet_max_residual"], a["low_rank_expected_matrix_error"]):
        close(error, 0)
    for key in ("eigen", "cholesky", "svd"):
        close(a["relative_errors"][key], 0)
    close(a["relative_errors"]["low_rank"], 1/math.sqrt(5))
    close(a["low_rank_spectral_error"], 2)
    close(a["svd_singular_values"][0],3)
    close(a["svd_singular_values"][1],2)
    close(a["svd_condition_number"],1.5)
    close(a["low_rank_frobenius_error"],2)
    close(a["low_rank_retained_squared_energy_fraction"],0.8)
    assert not a["runtime_certified"] and not a["independent_review_completed"]


def run() -> None:
    validate(assessment())
    close(frobenius_error(((1,2),(3,4)),((1,1),(3,4))),1)
    rejects(ValueError,frobenius_error,((1,2),),((1,2),(3,4)))
    rejects(ValueError,frobenius_error,((1,2),(3,)),((1,2),(3,4)))
    rejects(ValueError,frobenius_error,(),())
    rejects(ValueError,frobenius_error,((1,float("nan")),),((1,2),))
    print("PASS: Section 14.8 independent reference checks")

if __name__=="__main__":
    run()
