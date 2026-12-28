"""Independent analytic reference checks for Book 02 Section 16.9."""
import math
from collections.abc import Callable
from section_16_09 import Run

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from fractions import Fraction
from unittest.mock import patch
from section_16_09 import (TRAIN,HOLDOUT,STARTS,assessment,finite,price,
                           objective,gradient,curvature,analytical_rate,
                           optimize,price_metrics)

def near(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-8),(a,b)

def rejects(exc: type[Exception] | tuple[type[Exception], ...], fn: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+str(exc))

def check_candidate_evidence() -> None:
    a=assessment()
    for item in a["runs"]:
        # Independent closed form for every recorded iterate.
        initial = Fraction(str(item["start"])) - Fraction(1,20)
        factor = Fraction(3,10) if item["method"]=="gradient_descent" else Fraction(0)
        for k, record in enumerate(item["history"]):
            error = initial*factor**k
            assert record["iteration"] == k
            assert abs(record["rate"] - float(error+Fraction(1,20))) < 5e-16
            assert abs(record["gradient"] - float(14*error)) < 5e-15
            # Bound the squared-loss change from rounded rates and price residuals.
            assert abs(record["loss"]-float(7*error**2)) <= 14*abs(float(error))*1e-15 + 7e-30
        r=Fraction(str(item["rate"]))
        for name,rows in (("training",TRAIN),("holdout",HOLDOUT)):
            residuals=tuple(float(1000+1000*Fraction(str(time))*r-Fraction(str(value)))
                            for time,value in rows)
            actual=item["training"] if name=="training" else item["holdout"]
            assert len(actual["residuals"])==len(residuals)
            for observed,expected in zip(actual["residuals"],residuals):
                near(observed,expected)
            near(actual["mae"],sum(abs(e) for e in residuals)/len(residuals))
            near(actual["rmse"],math.sqrt(sum(e*e for e in residuals)/len(residuals)))
            near(actual["bias"],sum(residuals)/len(residuals))
            near(actual["max_abs"],max(abs(e) for e in residuals))
        near(item["recomputed_gradient"],float(14*(r-Fraction(1,20))))
        near(item["recomputed_loss"],float(7*(r-Fraction(1,20))**2))
        assert item["provisional_acceptance"] is True

    for fault in ("budget","wrong_rate","gradient","near_rate","far_rate","nan_loss",
                  "loss","history","method","count","start","truncated"):
        def altered(start: float, method: str) -> Run:
            result = optimize(start,method)
            if fault == "budget": result["status"]="max_iterations"
            if fault == "wrong_rate": result["rate"]=0.06
            if fault == "gradient": result["gradient"]=1
            if fault == "near_rate": result["rate"]=0.05+1e-9
            if fault == "far_rate": result["rate"]=0.05+8e-9
            if fault == "nan_loss": result["loss"]=math.nan
            if fault == "loss": result["loss"]=1
            if fault == "history": result["history"][0]["loss"]=math.inf
            if fault == "method": result["method"]="other"
            if fault == "count": result["iterations"]+=1
            if fault == "start": result["start"]=0.25
            if fault == "truncated": result["history"].pop()
            return result
        with patch("section_16_09.optimize",side_effect=altered):
            rejected=assessment()
        assert rejected["provisional_acceptance"] is False
        assert all(not item["provisional_acceptance"] for item in rejected["runs"])
        if fault=="near_rate":
            assert abs(rejected["runs"][0]["recomputed_gradient"])>1e-8
    with patch("section_16_09.optimize",return_value={"status":"gradient_tolerance",
               "rate":0.05,"gradient":0.0,"loss":0.0}):
        assert not assessment()["provisional_acceptance"]
    for starts in ((),(0.,),(-0.1,0.,0.)):
        with patch("section_16_09.STARTS",starts):
            assert not assessment()["provisional_acceptance"]
    assert optimize(0.1,step=1e-30)["status"]=="stagnation"
    assert optimize(0.05,method="newton")["iterations"]==0
    assert optimize(0.,method="newton",max_iterations=1)["status"]=="gradient_tolerance"

    with patch("section_16_09.HOLDOUT",((4.0,1203.0),)):
        rejected=assessment()
    near(rejected["analytical_rate"],0.05)
    assert rejected["provisional_acceptance"] is False
    for item in rejected["runs"]:
        near(item["holdout"]["residuals"][0],float(4000*Fraction(str(item["rate"]))-203))
        assert item["provisional_acceptance"] is False

    with patch("section_16_09.optimize",
               side_effect=lambda start,method:optimize(start,method,max_iterations=1)):
        partial=assessment()
    assert partial["provisional_acceptance"] is False
    assert any(item["status"]=="max_iterations" for item in partial["runs"])
    for invalid_rows in ((),((0,1000),),((1,float("nan")),),((True,1000),),((1,),)):
        rejects((ValueError,TypeError),price_metrics,0.05,invalid_rows)

def run() -> None:
    check_candidate_evidence()
    a=assessment()
    near(a["analytical_rate"],0.05)
    near(a["curvature"],14)
    near(objective(0.05),0)
    near(gradient(0.05),0)
    near(gradient(0),-0.7)
    near(price(0.05,4),1200)
    assert len(a["runs"])==6
    assert len(STARTS)==3
    for item in a["runs"]:
        assert item["status"]=="gradient_tolerance"
        near(item["rate"],0.05)
        assert abs(item["gradient"])<=1e-9
    for item in a["runs"]:
        if item["method"]=="newton" and item["start"]!=0.05:
            assert item["iterations"]==1
    near(a["training"]["mae"],0)
    near(a["training"]["rmse"],0)
    assert a["holdout"]["residuals"]==(-1.0,)
    near(a["holdout"]["rmse"],1)
    near(price_metrics(0.05,HOLDOUT)["bias"],-1)
    near(analytical_rate(TRAIN),0.05)
    assert a["provisional_acceptance"] is True
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,optimize,0,method="unknown")
    rejects(ValueError,optimize,0,step=0)
    rejects(ValueError,optimize,0,max_iterations=0)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 16.9 independent analytic reference checks")

if __name__=="__main__":
    run()
