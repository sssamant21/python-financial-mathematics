"""Independent reference checks for Book 02 Section 14.1."""
import math
from collections.abc import Callable
from typing import ParamSpec

P = ParamSpec("P")
from section_14_01 import finite,eigenpairs_symmetric_2x2,assessment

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
    solve = eigenpairs_symmetric_2x2
    for sign in (-1, 1):
        for power in (48, 50, 52):
            t = sign * 2.0**-power
            pair = solve(((1, t), (t, 1)))
            x, y = pair["eigenvectors"][0]
            close(x*y, sign/2)
            axes = solve(((1, 0), (0, 1+t)))
            assert axes["eigenvalues"] == (max(1, 1+t), min(1, 1+t))
            assert axes["eigenpair_residual_norms"] == (0, 0)
    t = 2.0**-27
    near = solve(((1, 1+t), (1+t, 1+2*t)))
    assert near["determinant"] == -(t*t)
    assert near["eigenvalues"][1] < 0
    assert not near["determinant_underflow"]
    tiny = solve(((1e-200, 0), (0, 1e-200)))
    assert tiny["determinant_underflow"]
    assert tiny["eigenvalues"] == (1e-200, 1e-200)
    rejects(ValueError, solve, ((1e200, 0), (0, 1e200)))
    rejects(ValueError, solve, ((1, 1e-200), (1e-200, 0)))
    p=assessment()["reference"]
    close(p["eigenvalues"][0],3)
    close(p["eigenvalues"][1],1)
    close(p["trace"],4)
    close(p["determinant"],3)
    for value,vector,residual in zip(p["eigenvalues"],p["eigenvectors"],
                                     p["eigenpair_residual_norms"]):
        close(math.hypot(*vector),1)
        close(residual,0)
        close(2*vector[0]+vector[1],value*vector[0])
        close(vector[0]+2*vector[1],value*vector[1])
    close(sum(x*y for x,y in zip(*p["eigenvectors"])),0)
    diagonal=eigenpairs_symmetric_2x2(((5,0),(0,2)))
    close(diagonal["eigenvalues"][0],5)
    close(diagonal["eigenvalues"][1],2)
    for value in diagonal["eigenpair_residual_norms"]:
        close(value,0)
    repeated=eigenpairs_symmetric_2x2(((2,0),(0,2)))
    close(repeated["eigenvalues"][0],2)
    close(repeated["eigenvalues"][1],2)
    zero=eigenpairs_symmetric_2x2(((0,0),(0,0)))
    close(zero["eigenvalues"][0],0)
    rejects(ValueError,eigenpairs_symmetric_2x2,((1,2),(3,4)))
    rejects(ValueError,eigenpairs_symmetric_2x2,((1,2,3),(4,5,6)))
    rejects(ValueError,eigenpairs_symmetric_2x2,((1,float("nan")),(float("nan"),2)))
    rejects(TypeError,finite,True,"entry")
    assert not p["runtime_certified"]
    print("PASS: Section 14.1 independent reference checks")

if __name__=="__main__":
    run()
