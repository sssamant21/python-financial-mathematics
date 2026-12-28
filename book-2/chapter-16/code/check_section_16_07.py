"""Independent analytic reference checks for Book 02 Section 16.7."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_16_07 import (assessment,finite,raw_quadratic,scaled_quadratic,
                           to_scaled,to_raw,double_well,double_well_gradient,
                           local_descent,multistart)

def close(a: float, b: float, rel: float = 1e-8, abs_: float = 1e-8) -> None:
    assert math.isclose(a,b,rel_tol=rel,abs_tol=abs_),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    peak = 0.050125946983772554
    maximum = multistart((peak,))
    assert maximum["runs"][0]["status"] == "gradient_tolerance"
    assert maximum["runs"][0]["curvature"] < 0
    assert maximum["best_observed"] is None
    mixed = multistart((peak,1e30,0.5,-0.5))
    assert mixed["runs"][1]["status"] == "no_descent"
    assert mixed["best_observed"] == mixed["runs"][3]
    assert local_descent(2,step=1e308)["status"] == "nonfinite_trial"
    extreme = multistart((1e100,0.5))
    assert extreme["rejected_starts"] == [{"index":0,"start":1e100,"status":"loss_out_of_range"}]
    assert extreme["best_observed"] == extreme["runs"][0]
    assert multistart((1e100,))["best_observed"] is None
    rejects(ValueError, multistart, (math.nan,))
    starts = [i/16 for i in range(-32,33)]
    grid = multistart(starts)
    with localcontext() as ctx:
        ctx.prec = 80
        values = []
        for item in grid["runs"]:
            assert item["status"] == "gradient_tolerance"
            x = Decimal(item["x"])
            tilt = Decimal(0.2)
            value = x**4-2*x*x+1+tilt*x
            assert item["objective"] == float(value)
            assert abs(4*x**3-4*x+tilt) <= Decimal("1e-9")
            assert 12*x*x-4 > 0
            values.append(value)
        assert grid["best_observed"] == grid["runs"][values.index(min(values))]
    assert multistart(starts[::-1])["best_observed"] == grid["best_observed"]
    a=assessment()
    close(a["raw_loss"],1)
    close(a["scaled_loss"],1)
    close(a["scaled_parameters"][0],1)
    close(a["scaled_parameters"][1],1)
    close(a["round_trip"][0],0.021)
    close(a["round_trip"][1],4)
    close(raw_quadratic(0.02,3),0)
    close(scaled_quadratic(0,0),0)
    close(double_well(1),0.2)
    close(double_well(-1),-0.2)
    close(double_well_gradient(0),0.2)
    close(double_well_gradient(1),0.2)
    close(double_well_gradient(-1),0.2)
    runs=a["multistart"]["runs"]
    assert len(runs)==4
    assert all(run["status"]=="gradient_tolerance" for run in runs)
    assert any(run["x"]<0 for run in runs)
    assert any(run["x"]>0 for run in runs)
    best = a["multistart"]["best_observed"]
    assert best is not None and best["x"] < 0
    assert a["multistart"]["global_optimality_certified"] is False
    close(best["gradient"],0,abs_=1e-9)
    rejects(TypeError,finite,True,"input")
    rejects(ValueError,raw_quadratic,float("nan"),1)
    rejects(ValueError,local_descent,0,step=0)
    rejects(ValueError,multistart,())
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 16.7 independent reference checks")

if __name__=="__main__":
    run()
