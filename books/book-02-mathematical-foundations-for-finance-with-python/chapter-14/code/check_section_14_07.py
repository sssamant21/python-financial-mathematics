"""Independent reference checks for Book 02 Section 14.7."""
import json
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from typing import ParamSpec
from section_14_07 import low_rank_diagonal_exposure,assessment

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


def check_adjacent() -> None:
    with localcontext() as ctx:
        ctx.prec = 100
        for n in range(1, 65):
            a = float(n)
            for b in (math.nextafter(a, 0), a, math.nextafter(a, math.inf)):
                r = low_rank_diagonal_exposure(a, b, 1)
                x, y = Decimal(a)**2, Decimal(b)**2
                assert r["retained_squared_energy_fraction"] == float(max(x,y)/(x+y))
                assert r["approximation"][0][0] == (a if a >= b else 0)
                assert r["spectral_error"] == r["frobenius_error"] == min(a,b)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    check_adjacent()
    reports=assessment()
    r0, r1, r2 = reports["rank_0"], reports["rank_1"], reports["rank_2"]
    for w, expected in [((2, 2), (0, 4, 0)), ((0, 1), (0, 2, 0)), ((1, 0), (0, 0, 0))]:
        lost = tuple(row[0]*w[0] + row[1]*w[1] for row in r1["residual"])
        assert lost == expected
        assert math.hypot(*lost) <= r1["spectral_error"]*math.hypot(*w)
    deficient = low_rank_diagonal_exposure(0, 2, 2)
    assert deficient["actual_rank"] == 1 and deficient["requested_rank"] == 2
    assert deficient["approximation"] == deficient["original"]
    almost = low_rank_diagonal_exposure(1, 2.0**-30, 1)
    assert almost["retained_squared_energy_fraction"] == 1
    assert almost["spectral_error"] == 2.0**-30
    rejects(TypeError, low_rank_diagonal_exposure, True, 2, 1)
    # JSON distinguishes an integer rank from a floating-point value.
    rejects(ValueError, low_rank_diagonal_exposure, 1, 2, json.loads("1.0"))
    close(r0["frobenius_error"],math.sqrt(20))
    close(r0["spectral_error"],4)
    close(r0["retained_squared_energy_fraction"],0)
    close(r1["frobenius_error"],2)
    close(r1["spectral_error"],2)
    close(r1["retained_squared_energy_fraction"],0.8)
    assert r1["approximation"]==((4.0,0.0),(0.0,0.0),(0.0,0.0))
    close(r2["frobenius_error"],0)
    close(r2["spectral_error"],0)
    close(r2["retained_squared_energy_fraction"],1)
    assert r2["actual_rank"]==2
    swapped=low_rank_diagonal_exposure(2,4,1)
    assert swapped["approximation"]==((0.0,0.0),(0.0,4.0),(0.0,0.0))
    tie=low_rank_diagonal_exposure(3,3,1)
    close(tie["frobenius_error"],3)
    zero=low_rank_diagonal_exposure(0,0,1)
    assert zero["retained_squared_energy_fraction"] is None
    assert zero["actual_rank"]==0
    rejects(ValueError,low_rank_diagonal_exposure,-1,2,1)
    rejects(ValueError,low_rank_diagonal_exposure,4,2,3)
    rejects(ValueError,low_rank_diagonal_exposure,4,2,True)
    rejects(ValueError,low_rank_diagonal_exposure,float("nan"),2,1)
    assert not r1["runtime_certified"]
    print("PASS: Section 14.7 independent reference checks")

if __name__=="__main__":
    run()
