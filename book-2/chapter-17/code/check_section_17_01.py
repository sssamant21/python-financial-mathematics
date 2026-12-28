"""Independent analytic reference checks for Book 02 Section 17.1."""
import math
from fractions import Fraction
from collections.abc import Callable
from itertools import product

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_17_01 import (assessment,finite,variance,feasibility,
                           minimum_variance_full_investment)

def near(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_caps() -> None:
    # Compare the reduced objective with both adjacent exactly funded pairs.
    unit = Fraction(1,2**53)
    caps = [i/32 for i in range(33)] + [0.3,0.6,0.7,math.nextafter(0.5,0.0)]
    def risk(x: Fraction) -> Fraction:
        return Fraction(7,220) + Fraction(11,100)*(x-Fraction(8,11))**2
    for u,v in product(caps,repeat=2):
        lo,hi = 1-Fraction(v),Fraction(u)
        if lo>hi:
            rejects(ValueError,minimum_variance_full_investment,u,v)
            continue
        result = minimum_variance_full_investment(u,v)
        x,y = Fraction(result["w1"]),Fraction(result["w2"])
        assert lo<=x<=hi and x+y==1
        assert result["feasibility"]["exactly_feasible"]
        assert result["variance"] == float(risk(x))
        for z in (x-unit,x+unit):
            if lo<=z<=hi:
                assert risk(x)<=risk(z)

def run() -> None:
    check_caps()
    assert feasibility(0,0)["active_inequalities"] == []
    assert not feasibility(0.75,0.25,0.25-2**-55,1,0.5)["feasible"]
    almost = feasibility(0.5,0.5,math.nextafter(0.5,0.0))
    assert almost["feasible"] and not almost["exactly_feasible"]
    assert almost["near_binding"] == ["w1_cap"] and not almost["active_inequalities"]
    singleton = feasibility(0.5,0.5,0.5,0.5,0)
    assert singleton["active_inequalities"] == ["w1_cap","w2_cap"]
    rejects(ValueError,feasibility,0.5,0.5,tolerance=-1)
    rejects(ValueError,feasibility,math.nan,1)
    a=assessment()
    assert a["contradictory_caps"] and not a["short_position"]["feasible"]
    assert a["interior"]["exactly_feasible"] and not a["zero_weights"]["feasible"]
    near(variance(0.6,0.4),0.0336)
    near(variance(0,0),0)
    near(a["full_investment"]["w1"],8/11)
    near(a["full_investment"]["w2"],3/11)
    near(a["capped"]["w1"],0.6)
    near(a["capped"]["w2"],0.4)
    assert a["full_investment"]["feasibility"]["feasible"]
    assert a["capped"]["feasibility"]["feasible"]
    assert a["example"]["feasible"]
    assert "w1_cap" in a["example"]["active_inequalities"]
    assert not a["infeasible_example"]["feasible"]
    near(a["infeasible_example"]["maximum_inequality_violation"],0.2)
    assert not feasibility(0,0)["feasible"]
    assert "w2_lower" in feasibility(1,0)["active_inequalities"]
    rejects(TypeError,finite,True,"x")
    rejects(ValueError,feasibility,0.5,0.5,cap1=1.2)
    rejects(ValueError,minimum_variance_full_investment,0.4,0.4)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 17.1 independent analytic reference checks")

if __name__=="__main__":
    run()
