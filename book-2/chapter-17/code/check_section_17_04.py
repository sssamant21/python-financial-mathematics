"""Independent analytic reference checks for Book 02 Section 17.4."""
import math
from fractions import Fraction
from collections.abc import Callable
from section_17_03 import portfolio, kkt_report as prior_report

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_17_04 import (TRANSITION,assessment,finite,variance,
                           optimal_portfolio,kkt_report,value_function,shadow_price)

def near(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-9),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_grid() -> None:
    t = Fraction(8,11)
    # Independent completed-square value, including the exact rational transition.
    assert Fraction(4,25)-Fraction(11,50)*t == 0
    assert (11*t*t-16*t+9)/100 == Fraction(7,220)
    for i in range(65):
        cap = i/64
        u = Fraction(cap)
        sol = optimal_portfolio(cap)
        old = portfolio(cap)
        assert sol["weights"] == old["weights"]
        assert sol["lambda"] == old["lambda"]
        assert sol["multipliers"] == old["multipliers"]
        assert sol["variance"] == old["variance"]
        check = kkt_report(sol)
        other = prior_report(old["weights"],old["lambda"],old["multipliers"],cap)
        assert check["passes"] and other["passes"]
        assert check["stationarity"] == other["stationarity"]
        assert check["complementarity"] == other["complementarity"]
        gap = max(Fraction(0), t-u)
        assert value_function(cap) == float(Fraction(7,220)+11*gap**2/100)
        assert shadow_price(cap) == float(11*gap/50)
        for j in range(i+1,65):
            d = min(Fraction(j-i,64),gap)
            benefit = 11*d*(2*gap-d)/100
            observed = value_function(cap)-value_function(j/64)
            assert abs(observed-float(benefit)) < 3e-17
            assert 0 <= benefit <= Fraction(11,50)*gap*Fraction(j-i,64)

def run() -> None:
    check_grid()
    bad = optimal_portfolio(0.6)
    bad["weights"] = (0.75,0.25)
    bad["multipliers"] = (-0.125,0.,0.)
    failed = kkt_report(bad)
    assert not failed["passes"] and failed["dual_violation"] == 0.125
    near(failed["primal_violation"],0.15)
    assert failed["tolerance"] == 1e-9
    assert not optimal_portfolio(TRANSITION)["model_cap_active"]
    assert optimal_portfolio(math.nextafter(TRANSITION,0))["model_cap_active"]
    a=assessment()
    near(a["transition"],8/11)
    assert len(a["cases"])==4
    assert all(c["kkt"]["passes"] for c in a["cases"])
    binding=optimal_portfolio(0.6)
    assert binding["regime"]=="binding"
    near(binding["weights"][0],0.6)
    near(binding["weights"][1],0.4)
    near(binding["variance"],0.0336)
    near(binding["lambda"],-0.084)
    near(shadow_price(0.6),0.028)
    assert 2 in kkt_report(binding)["active"]
    transition=optimal_portfolio(TRANSITION)
    assert transition["regime"]=="weakly_active_transition"
    near(transition["multipliers"][2],0)
    assert 2 in kkt_report(transition)["active"]
    inactive=optimal_portfolio(0.9)
    assert inactive["regime"]=="inactive"
    near(inactive["weights"][0],8/11)
    near(inactive["weights"][1],3/11)
    near(inactive["multipliers"][2],0)
    assert 2 not in kkt_report(inactive)["active"]
    endpoint=optimal_portfolio(0)
    assert endpoint["regime"]=="degenerate_endpoint"
    assert 0 in kkt_report(endpoint)["active"]
    assert 2 in kkt_report(endpoint)["active"]
    eps=1e-5
    derivative=(value_function(0.6+eps)-value_function(0.6-eps))/(2*eps)
    near(derivative,-shadow_price(0.6))
    near(variance(0.6,0.4),0.0336)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,optimal_portfolio,-0.1)
    rejects(ValueError,optimal_portfolio,1.1)
    rejects(ValueError,kkt_report,binding,-1)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 17.4 independent analytic reference checks")

if __name__=="__main__":
    run()
