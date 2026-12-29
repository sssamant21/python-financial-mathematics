"""Independent analytic reference checks for Book 02 Section 16.10."""
import math
from collections.abc import Callable
from unittest.mock import patch
from section_16_07 import multistart
from section_16_09 import assessment as project

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_16_10 import (TRAIN,HOLDOUT,assessment,finite,model_price,residuals,
                           loss,gradient,hessian,analytical_rate,solve,metrics,
                           portfolio_variance)

def near(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-8),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    with patch("section_16_10.solve",return_value=solve(0)):
        assert not assessment()["provisional_acceptance"]
    for key, bad in (("iterations",0), ("loss",-1e-15), ("gradient",1e-12)):
        def changed(start: float, method: str) -> dict[str, object]:
            return {**solve(start,method), key:bad}
        with patch("section_16_10.solve",side_effect=changed):
            assert not assessment()["provisional_acceptance"]
    assert solve(0.1,"gradient_descent",1e-30)["status"]=="stagnation"
    assert solve(0.05)["iterations"]==0
    assert solve(0,"newton",max_iterations=1)["status"]=="gradient_tolerance"
    wells = multistart((-0.5,0.5))["runs"]
    assert wells[0]["x"] < 0 < wells[1]["x"]
    assert all(w["curvature"]>0 and abs(w["gradient"])<=1e-9 for w in wells)
    assert wells[0]["objective"] < wells[1]["objective"]
    near(portfolio_variance(8/11,3/11),7/220)
    a=assessment()
    near(a["analytical_rate"],0.05)
    near(a["gradient_at_reference"],0)
    near(a["hessian"],14)
    near(loss(0.05),0)
    near(gradient(0),-0.7)
    near(model_price(0.05,4),1200)
    assert residuals(0.05,TRAIN)==(0.0,0.0,0.0)
    assert residuals(0.05,HOLDOUT)==(-1.0,)
    near(a["training_metrics"]["rmse"],0)
    near(a["holdout_metrics"]["rmse"],1)
    near(a["holdout_metrics"]["bias"],-1)
    near(a["portfolio_variance"],0.0336)
    near(portfolio_variance(1,0),0.04)
    near(metrics((-2,0,2))["mae"],4/3)
    near(metrics((-2,0,2))["rmse"],math.sqrt(8/3))
    near(metrics((-2,0,2))["bias"],0)
    assert len(a["runs"])==6 and a["provisional_acceptance"]
    other = {(r["method"],r["start"]):r for r in project()["runs"]}
    assert len(other)==6
    for run in a["runs"]:
        ref = other.pop((run["method"],run["start"]))
        assert run["iterations"] == ref["iterations"]
        assert abs(run["rate"]-ref["rate"])<=5e-16
        assert abs(run["gradient"]-ref["gradient"])<=5e-15
        assert abs(run["loss"]-ref["loss"])<=1e-24
    assert not other
    for item in a["runs"]:
        assert item["status"]=="gradient_tolerance"
        near(item["rate"],0.05)
    assert all(item["iterations"]==1 for item in a["runs"] if item["method"]=="newton")
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,model_price,0.05,0)
    rejects(ValueError,solve,0,method="unsupported")
    rejects(ValueError,solve,0,step=0)
    rejects(ValueError,solve,0,max_iterations=0)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 16.10 independent analytic reference checks")

if __name__=="__main__":
    run()
