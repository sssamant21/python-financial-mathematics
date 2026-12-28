"""Independent analytic reference checks for Book 02 Section 18.3."""
import math
from fractions import Fraction
from typing import Any, Callable
from section_18_03 import Result

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_18_03 import (assessment,finite,bisection,opposite_signs,
                           zero_coupon_residual,npv_residual)

def near(a: float,b: float,abs_: float=1e-10) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=abs_),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def audit(result: Result, target: Fraction) -> None:
    assert result["evaluations"]==2+len(result["trace"])
    lo,hi=map(Fraction,result["bracket"])
    assert lo<=target<=hi
    assert abs(Fraction(result["root"])-target)<=result["error_bound"]
    assert hi-lo<=result["width"]
    for step in result["trace"]:
        a,b=map(Fraction,step["bracket"])
        assert a<target<b and b-a<=step["width"]
        assert opposite_signs(*step["endpoint_values"])
        assert step["midpoint"]==float((a+b)/2)
        assert step["residual"]==float(Fraction(step["midpoint"])-target)


def run() -> None:
    a=assessment()
    expected=math.sqrt(10/9)-1
    near(a["yield_analytical"],expected)
    y=a["yield_solution"]
    assert y["status"] in ("converged","exact_root")
    near(y["root"],expected)
    lo,hi=map(Fraction,y["bracket"])
    assert 9*(1+lo)**2 <= 10 <= 9*(1+hi)**2
    assert y["width"]<=1e-9
    near(zero_coupon_residual(0),100)
    near(zero_coupon_residual(0.2),1000/1.44-900)
    assert opposite_signs(*a["yield_initial_signs"])
    n=a["npv_solution"]
    assert n["status"] in ("converged","exact_root")
    near(n["root"],0.1)
    assert npv_residual(0.1)<0
    assert Fraction(n["bracket"][0])<=Fraction(1,10)<=Fraction(n["bracket"][1])
    assert zero_coupon_residual(1e-18,1000,1000)<0
    assert zero_coupon_residual(-1e-18,1000,1000)>0
    rejects(ValueError,zero_coupon_residual,1e-18,5e-324,5e-324)
    assert opposite_signs(-1,2)
    assert not opposite_signs(0,1)
    # Endpoints, invalid brackets, nonfinite evaluations, and exhaustion.
    end=bisection(lambda x:x-1,1,2)
    assert end["status"]=="endpoint_root" and end["root"]==1
    rejects(ValueError,bisection,lambda x:x*x+1,-1,1)
    rejects(ValueError,bisection,lambda x:x,2,1)
    rejects(ValueError,bisection,lambda x:float("nan"),-1,1)
    rejects(ValueError,zero_coupon_residual,-1)
    rejects(TypeError,finite,True,"value")
    short=bisection(lambda x:x*x-2,1,2,1e-15,0,1)
    assert short["status"]=="max_iter"
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    assert short["iterations"]==1 and short["evaluations"]==4
    final=bisection(lambda x:x-.25,0,1,1e-10,0,1)
    assert final["iterations"]==1 and final["status"]=="exact_root"
    assert bisection(zero_coupon_residual,0,.2,1e-6,0,18)["iterations"]==18
    right=math.nextafter(1.,2.)
    middle=(Fraction(1)+Fraction(right))/2
    def adjacent(x: float) -> float:
        return float(Fraction(x)-middle)
    for tol,status in ((1e-20,"stagnation"),(math.ulp(1.),"converged")):
        result=bisection(adjacent,1,right,tol,0)
        assert result["status"]==status and result["evaluations"]==2
        assert result["error_bound"]==math.ulp(1.)
        audit(result,middle)
    rejects(ValueError,bisection,lambda x: x if x else math.nan,-1,1)
    rejects(ValueError,bisection,lambda x:x,-1,1,1e-12,0,True)
    assert opposite_signs(-math.ulp(0.),math.ulp(0.))
    for i in range(-64,65):
        target=Fraction(i,67)
        def linear(x: float) -> float:
            return float(Fraction(x)-target)
        for limit in (1,60):
            result=bisection(linear,-1,1,1e-12,0,limit)
            audit(result,target)
            assert result["iterations"]<=limit
            if i:
                assert result["status"]==("max_iter" if limit==1 else "converged")
            else:
                assert result["status"]=="exact_root"
    print("PASS: Section 18.3 independent analytic reference checks")

if __name__=="__main__":
    run()
