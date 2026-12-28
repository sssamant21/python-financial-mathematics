"""Independent reference checks for Book 02 Section 14.5."""
import math
from collections.abc import Callable
from typing import ParamSpec
from section_14_04 import classify
from section_14_05 import cholesky_2x2,solve_2x2,assessment

P = ParamSpec("P")


def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)


def check_pivots() -> None:
    for n in range(1, 33):
        for exponent in (-200, 0, 200):
            a = math.ldexp(n, exponent)
            for b in (a, -a):
                for d in (math.nextafter(a, 0), a, math.nextafter(a, math.inf)):
                    matrix = ((a, b), (b, d))
                    label = classify(matrix)["classification"]
                    if d <= a:
                        assert label == ("indefinite" if d < a else "positive_semidefinite")
                        rejects(ValueError, cholesky_2x2, matrix)
                        rejects(ValueError, solve_2x2, matrix, (0, 0))
                    else:
                        assert label == "positive_definite"
                        result = solve_2x2(matrix, (0, d-a))
                        assert result["solution"] == (-b/a, 1)
                        assert result["solve_residual_norm"] == 0
                        assert result["factorization"]["factor"][1][1] == math.sqrt(d-a)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    check_pivots()
    # The residual of the rounded 1/3 is nonzero even though 3*(1/3) rounds to 1.
    third = solve_2x2(((3, 0), (0, 1)), (1, 0))
    assert third["solve_residual_norm"] == 2.0**-54
    tiny = cholesky_2x2(((1e-200, 0), (0, 1e-200)))
    assert tiny["determinant_underflow"] and tiny["determinant_from_factor"] == 0
    rejects(ValueError, cholesky_2x2, ((1e200, 0), (0, 1e200)))
    rejects(ValueError, cholesky_2x2, ((2, 1), (math.nextafter(1, 2), 2)))
    rejects(TypeError, solve_2x2, ((1, 0), (0, 1)), (True, 1))
    rejects(ValueError, solve_2x2, ((1, 0), (0, 1)), (math.inf, 1))
    report=assessment()["reference"]
    factor=report["factorization"]
    l=factor["factor"]
    close(l[0][0],2)
    close(l[0][1],0)
    close(l[1][0],1)
    close(l[1][1],math.sqrt(2))
    for i,row in enumerate(((4,2),(2,3))):
        for j,value in enumerate(row):
            close(factor["reconstructed_matrix"][i][j],value)
    close(factor["determinant_from_factor"],8)
    close(factor["reconstruction_error_frobenius"],0)
    close(report["forward_solution"][0],3)
    close(report["forward_solution"][1],math.sqrt(2))
    close(report["solution"][0],1)
    close(report["solution"][1],1)
    close(report["solve_residual_norm"],0)
    diagonal=solve_2x2(((9,0),(0,4)),(6,8))
    close(diagonal["solution"][0],2/3)
    close(diagonal["solution"][1],2)
    rejects(ValueError,cholesky_2x2,((1,1),(1,1)))
    rejects(ValueError,cholesky_2x2,((1,0),(0,-1)))
    rejects(ValueError,cholesky_2x2,((1,2),(3,4)))
    rejects(ValueError,cholesky_2x2,((0,0),(0,0)))
    rejects(ValueError,cholesky_2x2,((1,float("nan")),(float("nan"),1)))
    rejects(ValueError,solve_2x2,((1,0),(0,1)),(1,))
    assert not factor["runtime_certified"]
    print("PASS: Section 14.5 independent reference checks")

if __name__=="__main__":
    run()
