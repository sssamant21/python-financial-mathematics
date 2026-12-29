"""Independent analytic reference checks for Book 02 Section 17.7."""
import math
from fractions import Fraction
from typing import Callable, Any

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_17_07 import (assessment,finite,covariance_valid,variance,
                           allocation,trade_report)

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
    assert covariance_valid()
    assert not covariance_valid(((0.04,0.01),(0.02,0.09)))
    assert not covariance_valid(((0.04,0.1),(0.1,0.09)))
    p=a["allocation"]
    assert p["feasible"]
    near(p["weights"][0],0.6)
    near(p["weights"][1],0.4)
    near(p["variance"],0.0336)
    near(variance((0.6,0.4)),0.0336)
    near(p["expected_return"],0.068)
    t=a["trades"]
    near(t["signed_trades"][0],100000)
    near(t["signed_trades"][1],-100000)
    near(t["gross_turnover"],0.2)
    near(t["gross_traded_notional"],200000)
    near(t["modeled_cost"],200)
    benchmark=allocation(1,1)
    near(benchmark["weights"][0],8/11)
    near(benchmark["weights"][1],3/11)
    rejects(ValueError,allocation,0.4,0.4)
    rejects(ValueError,allocation,-0.1,1)
    rejects(ValueError,trade_report,(0.6,0.4),(0.5,0.5),-1)
    rejects(TypeError,finite,True,"value")
    assert not a["assumptions"]["taxes_included"]
    assert not a["runtime_certified"]
    assert not a["independent_review_completed"]
    assert t["within_limits"] == (False,True)
    assert trade_report()["within_limits"] is None
    assert trade_report(limits=(100000,100000))["within_limits"] == (True,True)
    rejects(ValueError,trade_report,limits=(-1,0))
    rejects(ValueError,trade_report,limits=(math.nan,0))
    rejects(ValueError,allocation,.7,.3)
    assert covariance_valid(((1.,1.),(1.,1.)))
    assert not covariance_valid(((1e-200,2e-200),(2e-200,1e-200)))
    # Summing in binary64 first would reject the inside case.
    inside=math.nextafter(.5+1e-10,0.)
    trade_report((.5,inside))
    rejects(ValueError,trade_report,(.5,.5+1e-10))
    for i in range(33):
        for j in range(33):
            if i+j<32:
                rejects(ValueError,allocation,i/32,j/32)
                continue
            result=allocation(i/32,j/32)
            x,y=result["weights"]
            assert result["feasible"] and x<=i/32 and y<=j/32
            # The derivative must point into the normal cone with reversed sign.
            slope=0.22*x-0.16
            assert min(slope*(z-x) for z in (1-j/32,i/32))>=-1e-16
            near(result["variance"],7/220+0.11*(x-8/11)**2)
            near(result["expected_return"],.05+.03*x)
    for i in range(33):
        for j in range(33):
            delta=Fraction(i-j,32)
            audit=trade_report((i/32,1-i/32),(j/32,1-j/32),1000000,10,
                               limits=(125000,250000))
            assert audit["signed_trades"]==(float(1000000*delta),float(-1000000*delta))
            assert audit["gross_turnover"]==2*abs(delta)
            assert audit["gross_traded_notional"]==2000000*abs(delta)
            assert audit["modeled_cost"]==2000*abs(delta)
            assert audit["within_limits"]==(abs(delta)<=1/8,abs(delta)<=1/4)
    print("PASS: Section 17.7 independent analytic reference checks")

if __name__=="__main__":
    run()
