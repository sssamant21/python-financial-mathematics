"""Independent mathematical checks for Book 02 Section 14.4."""
import math
from collections.abc import Callable
from typing import ParamSpec
from section_14_03 import quadratic_form
from section_14_04 import classify,assessment

P = ParamSpec("P")


def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)


def check_bands() -> None:
    # Analytic eigenvalues are a+b and a-b, including the (9,6) regression.
    for a in range(-10, 11):
        for b in range(11):
            roots = (a+b, a-b)
            for edge in map(abs, roots):
                for t in (math.nextafter(edge, 0), float(edge), math.nextafter(edge, math.inf)):
                    expected = tuple((v > t) - (v < -t) for v in roots)
                    result = classify(((a, b), (b, a)), t)
                    assert result["eigenvalue_signs"] == expected, (a, b, t, result)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    check_bands()
    assert quadratic_form(((2, 1), (1, 2)), (2, 1))["quadratic_value"] == 14
    assert quadratic_form(((1, 1), (1, 1)), (1, -1))["quadratic_value"] == 0
    rejects(ValueError, classify, ((0, 1e-14), (0, 0)))
    rejects(ValueError, classify, ((1, 2),))
    rejects(TypeError, classify, ((1, 0), (0, 1)), True)
    tiny = classify(iter(((1e-200, 0), (0, 1e-200))))
    assert tiny["determinant_underflow"] and tiny["classification"] == "positive_definite"
    assert classify(((9, 6), (6, 9)), 3)["classification"] == "positive_semidefinite"
    assert classify(((-9, 6), (6, -9)), 3)["classification"] == "negative_semidefinite"
    cases=assessment()["cases"]
    for expected,report in cases.items():
        assert report["classification"]==expected,(expected,report)
        assert report["absolute_eigenvalue_tolerance"]==0
        assert report["runtime_certified"] is False
    close(cases["positive_definite"]["eigenvalues"][0],3)
    close(cases["positive_definite"]["eigenvalues"][1],1)
    close(cases["positive_definite"]["determinant"],3)
    close(cases["positive_semidefinite"]["eigenvalues"][0],2)
    close(cases["positive_semidefinite"]["eigenvalues"][1],0)
    assert classify(((0,0),(0,2)))["classification"]=="positive_semidefinite"
    assert classify(((0,0),(0,-2)))["classification"]=="negative_semidefinite"
    assert classify(((1e-8,0),(0,-1e-8)))["classification"]=="indefinite"
    assert classify(((1e-8,0),(0,-1e-8)),1e-7)["classification"]=="numerically_zero"
    rejects(ValueError,classify,((1,2),(3,4)))
    rejects(ValueError,classify,((1,0),(0,1)),-0.1)
    rejects(ValueError,classify,((1,0),(0,1)),float("nan"))
    rejects(ValueError,classify,((1,float("inf")),(float("inf"),1)))
    print("PASS: Section 14.4 independent mathematical checks")

if __name__=="__main__":
    run()
