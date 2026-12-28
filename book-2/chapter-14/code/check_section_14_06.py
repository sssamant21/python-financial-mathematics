"""Independent checks for Book 02 Section 14.6."""
import math
from collections.abc import Callable
from fractions import Fraction
from typing import ParamSpec
from section_14_06 import diagonal_exposure_svd,assessment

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
    solve = diagonal_exposure_svd
    swapped = solve(2, 3, iter((4, 9, 0)))
    assert swapped["singular_values"] == (3, 2)
    assert swapped["singular_values_factor_order"] == (2, 3)
    assert swapped["reconstructed_matrix"] == ((2, 0), (0, 3), (0, 0))
    assert swapped["positions"] == (2, 3)
    third = solve(3, 2, (1, 0, 0))
    assert third["signed_residual"] == (2.0**-54, 0, 0)
    assert third["half_squared_residual"] == 2.0**-109
    tiny = solve(1, 1, (0, 0, 1e-200))
    assert tiny["objective_underflow"] and tiny["half_squared_residual"] == 0
    assert not swapped["objective_underflow"]
    big = solve(1, 1, (0, 0, 1.5e154))
    assert big["half_squared_residual"] == float(Fraction(1.5e154)**2/2)
    rejects(ValueError, solve, 1, 1, (0, 0, 2e154))
    rejects(ValueError, solve, 2, 1, (math.ulp(0.0), 0, 0))
    rejects(TypeError, solve, True, 2, (1, 2, 3))
    for t in (math.nextafter(2, 0), 2.0, math.nextafter(2, 3)):
        cut = solve(3, 2, (6, 4, 5), t)
        assert cut["positions"] == (2, 2 if t < 2 else 0)
        assert cut["half_squared_residual"] == (12.5 if t < 2 else 20.5)
        assert cut["condition_number_full_column_rank"] == 1.5
    result=assessment()
    p=result["reference"]
    assert p["rank_at_tolerance"]==2
    close(p["singular_values"][0],3)
    close(p["singular_values"][1],2)
    assert p["condition_number_full_column_rank"] == 1.5
    for got,expected in zip(p["positions"],(2,2)):
        close(got,expected)
    for got,expected in zip(p["achieved_exposure"],(6,4,0)):
        close(got,expected)
    for got,expected in zip(p["signed_residual"],(0,0,5)):
        close(got,expected)
    close(p["half_squared_residual"],12.5)
    q=result["rank_deficient"]
    assert q["rank_at_tolerance"]==1
    assert q["condition_number_full_column_rank"] is None
    close(q["positions"][1],0)
    close(q["half_squared_residual"],20.5)
    small=diagonal_exposure_svd(3,1e-9,(6,4,5),rank_tolerance=1e-8)
    assert small["rank_at_tolerance"]==1
    close(small["positions"][1],0)
    zero=diagonal_exposure_svd(0,0,(0,0,5))
    assert zero["rank_at_tolerance"]==0
    close(zero["half_squared_residual"],12.5)
    rejects(ValueError,diagonal_exposure_svd,-1,2,(6,4,5))
    rejects(ValueError,diagonal_exposure_svd,3,2,(6,4))
    rejects(ValueError,diagonal_exposure_svd,3,2,(6,4,5),-0.1)
    rejects(ValueError,diagonal_exposure_svd,3,float("nan"),(6,4,5))
    assert not p["runtime_certified"]
    print("PASS: Section 14.6 independent reference checks")

if __name__=="__main__":
    run()
