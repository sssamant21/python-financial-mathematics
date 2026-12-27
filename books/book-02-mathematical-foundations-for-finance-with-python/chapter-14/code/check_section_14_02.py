"""Independent reference checks for Book 02 Section 14.2."""
import math
from collections.abc import Callable
from typing import ParamSpec
from section_14_02 import decompose,apply,assessment

P = ParamSpec("P")


def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    tiny = decompose(((1e-200, 0), (0, 1e-200)))
    assert tiny["determinant_underflow"] and tiny["determinant"] == 0
    assert not decompose(((1, 1), (1, 1)))["determinant_underflow"]
    delta = 1e-13
    adjusted = decompose(((0, delta), (0, 0)))
    displacement = delta / math.sqrt(2)
    for field in (adjusted["symmetrization_error_frobenius"],
                  adjusted["reconstruction_error_frobenius"]):
        assert math.isclose(field, displacement, rel_tol=1e-14, abs_tol=0)
    assert adjusted["determinant"] == -(delta/2)**2
    assert apply(((0, 3), (-1, 2)), iter((2, -1)))["product"] == (-3, -4)
    rejects(ValueError, apply, ((1, 0), (0, 1)), iter((1, 2, 3)))
    p=assessment()
    d=p["decomposition"]
    close(d["eigenvalues"][0],3)
    close(d["eigenvalues"][1],1)
    reference=((2,1),(1,2))
    for i in range(2):
        for j in range(2):
            close(d["reconstructed_matrix"][i][j],reference[i][j])
    close(d["reconstruction_error_frobenius"],0)
    close(d["orthogonality_error_frobenius"],0)
    for residual in d["eigenpair_residual_norms"]:
        close(residual,0)
    assert d["symmetrization_error_frobenius"] == 0
    # Project onto the returned directions, including either sign convention.
    vectors = d["eigenvectors"]
    y = [2*v[0] for v in vectors]
    for i in range(2):
        close(sum(d["eigenvalues"][j]*y[j]*vectors[j][i] for j in range(2)),
              p["example"]["product"][i])
    close(sum(w*t*t for w, t in zip(d["eigenvalues"], y)), 8)
    close(d["trace"],4)
    close(d["determinant"],3)
    close(p["example"]["product"][0],4)
    close(p["example"]["product"][1],2)
    close(p["example"]["quadratic_form"],8)
    for matrix in (((5,0),(0,2)),((2,0),(0,2)),((0,0),(0,0)),((-1,0),(0,3))):
        result=decompose(matrix)
        for i in range(2):
            for j in range(2):
                close(result["reconstructed_matrix"][i][j],matrix[i][j])
    rejects(ValueError,decompose,((1,2),(3,4)))
    rejects(ValueError,decompose,((1,float("inf")),(float("inf"),1)))
    rejects(ValueError,apply,((2,1),(1,2)),(1,))
    assert not d["runtime_certified"]
    print("PASS: Section 14.2 independent reference checks")

if __name__=="__main__":
    run()
