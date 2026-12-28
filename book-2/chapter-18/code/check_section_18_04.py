"""Independent analytic reference checks for Book 02 Section 18.4."""
import math
from decimal import Decimal, localcontext
from fractions import Fraction
from typing import Callable,Any
from section_18_04 import Result, newton_step

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_18_04 import (assessment,finite,safeguarded_newton,
                           zero_coupon,zero_coupon_derivative,npv,npv_derivative)

def near(a: float,b: float,tol: float=1e-9) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=tol),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def audit(result: Result, target: Decimal) -> None:
    bracket=result["initial_bracket"]
    accepted=0
    for step in result["trace"]:
        assert step["bracket"]==bracket
        lo,hi=map(Fraction,bracket)
        assert Decimal(bracket[0])<target<Decimal(bracket[1])
        fa,fb=step["endpoint_values"]
        assert fa<0<fb or fb<0<fa
        point=step["proposal"]
        assert lo<point<hi
        if step["decision"]=="newton":
            accepted+=1
            assert point!=step["iterate"]
            assert (3*lo+hi)/4<point<(lo+3*hi)/4
            assert point==step["iterate"]-step["value"]/step["derivative"]
        else:
            assert point==float((lo+hi)/2)
        bracket=step["retained"]
        assert bracket in ((float(lo),point),(point,float(hi)),(point,point))
    assert result["iterations"]==len(result["trace"])<=result["max_iter"]
    assert result["newton_steps"]==accepted
    assert result["bisection_steps"]==len(result["trace"])-accepted
    left,right=result["bracket"]
    assert Decimal(left)<=target<=Decimal(right)
    assert abs(Decimal(result["root"])-target)<=Decimal(result["error_bound"])
    if result["status"]=="converged":
        assert Fraction(right)-Fraction(left)<=Fraction(result["atol"])+Fraction(result["rtol"])*max(abs(Fraction(left)),abs(Fraction(right)))


def run() -> None:
    a=assessment()
    expected=(10/9)**0.5-1
    y=a["zero_coupon"]
    assert y["status"] in ("converged","exact_root")
    near(y["root"],expected)
    with localcontext() as ctx:
        ctx.prec=100
        audit(y,(Decimal(10)/9).sqrt()-1)
        audit(a["npv"],Decimal("0.1"))
        for i in range(2,130):
            def quadratic(x: float) -> float:
                return float(Fraction(x)**2-i)
            for mode in (0,1):
                def derivative(x: float) -> float:
                    return 2*x if mode else 0.
                result=safeguarded_newton(quadratic,derivative,0,16)
                assert result["status"] in ("converged","exact_root")
                audit(result,Decimal(i).sqrt())
                assert result["residual"]==quadratic(result["root"])
                if not mode:
                    assert result["newton_steps"]==0

    assert y["width"]<1e-9
    near(zero_coupon(0),100)
    near(zero_coupon(0.2),1000/1.44-900)
    near(zero_coupon_derivative(0),-2000)
    n=a["npv"]
    assert n["status"] in ("converged","exact_root")
    near(n["root"],0.1)
    assert npv(0.1)<0
    near(npv_derivative(0.1),-1100/1.21)
    # A zero derivative must trigger a safe midpoint fallback.
    fallback=safeguarded_newton(lambda x:x*x-2,lambda x:0.0,1,2)
    assert fallback["status"] in ("converged","exact_root")
    near(fallback["root"],math.sqrt(2))
    assert fallback["bisection_steps"]>0
    # Endpoint root, invalid bracket, nonfinite derivative, and exhaustion.
    endpoint=safeguarded_newton(lambda x:x-1,lambda x:1,1,2)
    assert endpoint["status"]=="endpoint_root"
    rejects(ValueError,safeguarded_newton,lambda x:x*x+1,lambda x:2*x,-1,1)
    rejects(ValueError,safeguarded_newton,lambda x:x,lambda x:1,2,1)
    rejects(ValueError,safeguarded_newton,lambda x:x-0.25,lambda x:float("nan"),-1,1)
    rejects(ValueError,zero_coupon,-1)
    rejects(TypeError,finite,True,"value")
    exhausted=safeguarded_newton(lambda x:x*x-2,lambda x:0,1,2,1e-15,0,1)
    assert exhausted["status"]=="max_iter"
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    assert newton_step(1.,1.,0.) is None
    assert newton_step(1.,1.,math.ulp(0.)) is None
    rejects(ValueError,npv_derivative,1e308)
    rejects(ValueError,zero_coupon_derivative,1e308)
    rejects(ValueError,safeguarded_newton,lambda x:x if x else math.inf,lambda x:1,-1,1)
    for slope,reason in ((0.,"zero_derivative"),(1.,"outside_middle_half"),
                         (math.ulp(0.),"nonfinite_proposal"),(1e300,"unchanged_proposal")):
        edge=safeguarded_newton(lambda x:x-.25,lambda x:slope,0,1,1e-12,0,1)
        assert edge["trace"][0]["decision"]==reason
        assert edge["status"]=="exact_root" and edge["iterations"]==1
    right=math.nextafter(1.,2.)
    half=(Fraction(1)+Fraction(right))/2
    for tol,status in ((1e-20,"stagnation"),(math.ulp(1.),"converged")):
        adjacent=safeguarded_newton(lambda x:float(Fraction(x)-half),lambda x:1,1,right,tol,0)
        assert adjacent["status"]==status and adjacent["error_bound"]==right-1
    print("PASS: Section 18.4 independent analytic reference checks")

if __name__=="__main__":
    run()
