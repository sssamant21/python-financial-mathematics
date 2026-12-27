"""Independent reference checks for Book 02 Section 14.3."""
import math
from collections.abc import Callable
from typing import ParamSpec
from section_14_03 import quadratic_form,finite,assessment
from section_14_02 import apply, decompose

P = ParamSpec("P")


def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)


def check_derivatives() -> None:
    matrix = ((2, 1), (1, 2))
    point = (2, 1)
    report = quadratic_form(matrix, point)
    h = 1/8
    for i in range(2):
        step = (h, 0.0) if i == 0 else (0.0, h)
        plus = quadratic_form(matrix, (point[0]+step[0], point[1]+step[1]))
        minus = quadratic_form(matrix, (point[0]-step[0], point[1]-step[1]))
        slope = (plus["quadratic_value"] - minus["quadratic_value"])/(2*h)
        assert slope == report["gradient"][i]
        for j in range(2):
            curvature = (plus["gradient"][j] - minus["gradient"][j])/(2*h)
            assert curvature == report["hessian"][j][i]


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    check_derivatives()
    # The skew part changes Ax but leaves the scalar unchanged.
    asymmetric = ((2, 4), (-2, 2))
    direct = apply(asymmetric, (2, 1))
    assert direct["product"] == (8, -2)
    assert direct["quadratic_form"] == 14
    rejects(ValueError, quadratic_form, asymmetric, (2, 1))
    rejects(ValueError, quadratic_form, ((2, 1), (math.nextafter(1, 2), 2)), (2, 1))
    rejects(ValueError, quadratic_form, ((1,), (2,)), (1, 1))
    rejects(TypeError, quadratic_form, ((1, 0), (0, 1)), (True, 0))
    covariance = ((0.04, 0.01), (0.01, 0.09))
    portfolio = quadratic_form(covariance, (0.6, 0.4))
    close(portfolio["quadratic_value"], 0.0336)
    close(math.sqrt(portfolio["quadratic_value"]), math.sqrt(21)/25)
    for factor in (-2, 0, 0.5):
        scaled = quadratic_form(((2, 1), (1, 2)), (2*factor, factor))
        assert scaled["quadratic_value"] == 14*factor**2
        assert scaled["gradient"] == (10*factor, 8*factor)
        assert scaled["hessian"] == ((4, 2), (2, 4))
    report=assessment()
    p=report["reference"]
    close(p["quadratic_value"],14)
    close(p["polynomial_value"],14)
    close(p["matrix_vector_product"][0],5)
    close(p["matrix_vector_product"][1],4)
    close(p["gradient"][0],10)
    close(p["gradient"][1],8)
    assert p["hessian"]==((4.0,2.0),(2.0,4.0))
    close(report["scaled"]["quadratic_value"],56)
    spectral=decompose(((2,1),(1,2)))
    x=(2,1)
    value=0.0
    for eigenvalue,v in zip(spectral["eigenvalues"],spectral["eigenvectors"]):
        coordinate=x[0]*v[0]+x[1]*v[1]
        value+=eigenvalue*coordinate**2
    close(value,14)
    for m,x in [(((1,0),(0,1)),(3,4)),(((0,1),(1,0)),(2,3)),
                (((-1,0),(0,2)),(1,2))]:
        q=quadratic_form(m,x)
        close(q["quadratic_value"],q["polynomial_value"])
    rejects(ValueError,quadratic_form,((1,2),(3,4)),(1,1))
    rejects(ValueError,quadratic_form,((1,0),(0,1)),(1,))
    rejects(ValueError,quadratic_form,((1,0),(0,1)),(float("nan"),1))
    rejects(TypeError,finite,True,"entry")
    assert not p["runtime_certified"]
    print("PASS: Section 14.3 independent reference checks")

if __name__=="__main__":
    run()
