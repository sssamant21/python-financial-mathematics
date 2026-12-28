"""Independent reference checks for Book 02 Section 17.8."""
import math
from fractions import Fraction
from typing import Any, Callable
from section_17_06 import solve

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_17_08 import assessment,finite,verify

def near(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-9),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: Any,**kwargs: Any) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    a=assessment()
    good=a["valid"]
    assert good["passes"] and good["convex_hessian_certified"]
    near(good["objective"],0.0336)
    near(good["gradient"][0],0.056)
    near(good["gradient"][1],0.084)
    near(good["equality_residual"],0)
    assert good["inequality_residuals"]==(-0.6,-0.4,0.0)
    for residual in (good["primal_violation"],good["dual_violation"],
                     good["stationarity_norm"],good["complementarity_norm"]):
        near(residual,0)
    assert not a["cap_violation"]["passes"]
    near(a["cap_violation"]["primal_violation"],0.1)
    assert not a["nonstationary"]["passes"]
    near(a["nonstationary"]["primal_violation"],0)
    assert a["nonstationary"]["stationarity_norm"]>0
    assert not verify((0.6,0.4),-0.084,(0,0,-0.028))["passes"]
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,verify,(0.6,),-0.084,(0,0,0.028))
    rejects(ValueError,verify,(0.6,0.4),-0.084,(0,0,0.028),0.6,-1)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    assert good["duality_gap"] is not None and 0 < good["duality_gap"] < 1e-30
    assert a["cap_violation"]["duality_gap"] is None
    assert not verify((.6,.4),-.084,(0,0,.028),stationarity_tol=0)["passes"]
    assert verify((.5,math.nextafter(.5,1)),0,(0,0,0))["equality_residual"] == 2**-53
    rejects(ValueError,verify,(1e308,-1e308),0,(0,0,0))
    rejects(ValueError,verify,(math.ulp(0.),0),0,(0,0,0))
    rejects(ValueError,verify,(0,1),0,(0,0,0),dual_tol=math.nan)
    rejects(ValueError,verify,(0,1),0,(0,0,0),complementarity_tol=-1)
    # Each rejected example isolates one family of residuals.
    primal=verify((.5,.75),-.145,(0,0,.09),.5)
    assert not primal["passes"] and primal["primal_violation"]==.25
    assert primal["stationarity_norm"]<1e-16 and primal["complementarity_norm"]==0
    dual=verify((0,1),-.18,(-.125,0,.035),0)
    assert not dual["passes"] and dual["dual_bound_exact"] is None
    assert verify((0,1),-.18,(-.125,0,.035),0,dual_tol=.125)["passes"]
    comp=verify((.5,.5),-.1,(0,0,.05),.6)
    assert not comp["passes"] and comp["stationarity_norm"]<1e-16
    assert verify((.5,.5),-.1,(0,0,.05),.6,complementarity_tol=.006)["passes"]
    for i in range(33):
        cap=i/32
        s=solve(cap)
        optimal=verify(s["weights"],s["lambda"],s["multipliers"],cap)
        assert optimal["passes"]
        for j in range(33):
            r=verify((j/32,1-j/32),s["lambda"],s["multipliers"],cap)
            assert r["passes"] == (j==i and 11*i<=8*32)
            assert r["dual_bound_exact"] is not None
            bound=Fraction(r["dual_bound_exact"])
            z=min(Fraction(i,32),Fraction(8,11))
            optimum=Fraction(7,220)+Fraction(11,100)*(z-Fraction(8,11))**2
            assert 0 <= optimum-bound < Fraction(1,10**30)
            if j>i:
                assert r["duality_gap"] is None
            else:
                x=Fraction(j,32)
                value=Fraction(7,220)+Fraction(11,100)*(x-Fraction(8,11))**2
                assert r["duality_gap"] == float(value-bound)
    print("PASS: Section 17.8 independent analytic reference checks")

if __name__=="__main__":
    run()
