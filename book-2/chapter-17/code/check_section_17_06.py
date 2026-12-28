"""Independent analytic reference checks for Book 02 Section 17.6."""
import math
from fractions import Fraction
from typing import Callable, Any
from section_17_03 import portfolio
from section_17_06 import verify_solution

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_17_06 import (assessment,finite,variance,gradient,
                           positive_definite,solve,kkt_report)

def near(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-9),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    a=assessment()
    assert positive_definite()
    s=a["solution"]
    near(s["weights"][0],0.6)
    near(s["weights"][1],0.4)
    near(s["variance"],0.0336)
    near(s["gradient"][0],0.056)
    near(s["gradient"][1],0.084)
    near(s["lambda"],-0.084)
    near(s["multipliers"][2],0.028)
    assert a["kkt"]["passes"]
    near(a["kkt"]["equality_residual"],0)
    for v in a["kkt"]["stationarity"]+a["kkt"]["complementarity"]:
        near(v,0)
    near(variance(0.6,0.4),0.0336)
    assert gradient(0.6,0.4)==s["gradient"]
    benchmark=a["benchmark"]
    near(benchmark["weights"][0],8/11)
    near(benchmark["weights"][1],3/11)
    near(benchmark["variance"],7/220)
    near(benchmark["multipliers"][2],0)
    assert kkt_report(benchmark)["passes"]
    eps=1e-5
    derivative=(solve(0.6+eps)["variance"]-solve(0.6-eps)["variance"])/(2*eps)
    near(derivative,-0.028)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,solve,-0.1)
    rejects(ValueError,solve,1.1)
    rejects(ValueError,kkt_report,s,-1)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    assert a["benchmark_kkt"]["passes"]
    for i in range(257):
        cap = i/256
        result = solve(cap)
        prior = portfolio(cap)
        x = min(Fraction(i,256), Fraction(8,11))
        expected = Fraction(7,220) + Fraction(11,100)*(x-Fraction(8,11))**2
        assert result["weights"] == prior["weights"] == (float(x),float(1-x))
        assert result["multipliers"] == prior["multipliers"]
        assert result["lambda"] == prior["lambda"]
        assert math.isclose(result["variance"],float(expected),rel_tol=1e-15)
        report = verify_solution(result,cap)
        assert report["dual_violation"] == 0 and report["tolerance"] == 1e-9
    for t in (0.,0.125,1.):
        endpoint=solve(0)
        endpoint["multipliers"]=(t,0.,0.16+t)
        assert kkt_report(endpoint)["passes"]
    endpoint["multipliers"]=(-0.125,0.,0.035)
    invalid=kkt_report(endpoint)
    assert not invalid["passes"] and invalid["dual_violation"] == 0.125
    assert max(map(abs,invalid["stationarity"])) < 1e-15
    assert not kkt_report(s,0)["passes"]
    rejects(ValueError,verify_solution,benchmark,0.6)
    altered=s.copy()
    altered["variance"]=0.
    rejects(ValueError,verify_solution,altered,0.6)
    altered=s.copy()
    altered["gradient"]=(0.,0.)
    rejects(ValueError,verify_solution,altered,0.6)
    near(solve(0.61)["variance"]-s["variance"],-0.000269)
    print("PASS: Section 17.6 independent analytic reference checks")

if __name__=="__main__":
    run()
