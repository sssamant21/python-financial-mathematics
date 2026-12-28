"""Independent analytic reference checks for Book 02 Section 17.3."""
import math
from fractions import Fraction
from collections.abc import Callable

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_17_03 import (assessment,finite,variance,portfolio,kkt_report,
                           scalar_example)

def near(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-9),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_caps() -> None:
    transition = 8/11
    caps = [i/256 for i in range(257)] + [
        math.nextafter(transition,0),transition,math.nextafter(transition,1)]
    for u in caps:
        sol = portfolio(u)
        # Reduced variance has derivative (22*x-16)/100.
        x = min(Fraction(u), Fraction(16,22))
        y = 1-x
        assert sol["weights"] == (float(x),float(y))
        assert sol["model_cap_active"] == (Fraction(u)*11 <= 8)
        assert sol["multipliers"] == (0.,0.,float((16-22*x)/100))
        assert sol["lambda"] == float(-(2*x+18*y)/100)
        near(sol["variance"],float((11*x*x-16*x+9)/100))
        assert kkt_report(sol["weights"],sol["lambda"],sol["multipliers"],u,1e-15)["passes"]
    for i in range(1,130):
        u,h = i/160,1/2048
        slope = (portfolio(u+h)["variance"]-portfolio(u-h)["variance"])/(2*h)
        assert abs(slope+portfolio(u)["multipliers"][2]) < 1e-12

def run() -> None:
    check_caps()
    # Two valid dual choices at the singleton feasible set.
    for t in (0.,0.25):
        assert kkt_report((0,1),-0.18,(t,0,0.16+t),0)["passes"]
    # Isolate negative multipliers and a positive multiplier on a slack cap.
    assert not kkt_report((0,1),-0.18,(-0.125,0,0.035),0)["passes"]
    assert not kkt_report((0.6,0.4),-0.084,(0,0,0.028),0.8)["passes"]
    assert not kkt_report((0.6,0.4),0,(0,0,0.028),0.6)["passes"]
    for tol, expected in ((1.,False),(math.nextafter(1.,2.),True)):
        r = kkt_report((2.,2**-54),0,(0,0,0),1,tol)
        assert r["equality_residual"] == 1 and r["passes"] is expected
    rejects(ValueError,kkt_report,(0,1),0,(0,0,0),1,-1)
    rejects(ValueError,kkt_report,(0,1),0,(0,0,math.nan))
    a=assessment()
    s=a["solution"]
    near(a["centered_sensitivity"],-s["multipliers"][2])
    near(s["weights"][0],0.6)
    near(s["weights"][1],0.4)
    near(s["variance"],0.0336)
    near(s["lambda"],-0.084)
    near(s["multipliers"][2],0.028)
    near(variance(*s["weights"]),0.0336)
    assert a["kkt"]["passes"]
    near(a["kkt"]["equality_residual"],0)
    for v in a["kkt"]["stationarity"]:
        near(v,0)
    for v in a["kkt"]["complementarity"]:
        near(v,0)
    near(a["scalar"]["x"],0.6)
    near(a["scalar"]["multipliers"][1],0.4)
    near(a["scalar"]["stationarity"],0)
    relaxed=portfolio(0.8)
    near(relaxed["weights"][0],8/11)
    near(relaxed["multipliers"][2],0)
    assert kkt_report(relaxed["weights"],relaxed["lambda"],
                      relaxed["multipliers"],relaxed["cap"])["passes"]
    assert not kkt_report((0.8,0.2),-0.084,(0,0,0.028),0.6)["passes"]
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,portfolio,-0.1)
    rejects(ValueError,portfolio,1.1)
    rejects(ValueError,kkt_report,(0.6,0.4),-0.084,(0,0))
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 17.3 independent analytic reference checks")

if __name__=="__main__":
    run()
