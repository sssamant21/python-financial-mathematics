"""Independent analytic reference checks for Book 02 Section 18.7."""
import math
from decimal import Decimal, localcontext
from fractions import Fraction
from typing import Callable, Any

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_18_07 import (assessment,finite,forward_difference,central_difference,
                           second_difference,zero_price,trapezoid,simpson,
                           continuous_cashflow_pv)

def near(a: float,b: float,rel: float=1e-6,abs_: float=1e-8) -> None:
    assert math.isclose(a,b,rel_tol=rel,abs_tol=abs_),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    a=assessment()
    r=0.05
    p=1000/(1+r)**2
    near(a["price"],p,rel=1e-12)
    d1=-2000/(1+r)**3
    d2=6000/(1+r)**4
    near(a["forward_derivative"],d1,rel=3e-4)
    near(a["central_derivative"],d1,rel=1e-7)
    near(a["second_derivative"],d2,rel=1e-6)
    near(a["numerical_duration"],2/(1+r),rel=1e-7)
    near(a["numerical_convexity"],6/(1+r)**2,rel=1e-6)
    near(forward_difference(lambda x:x*x,2,1e-4),4,rel=3e-5)
    near(central_difference(lambda x:x*x,2,1e-4),4,rel=1e-10)
    near(second_difference(lambda x:x*x,2,1e-3),2,rel=1e-8)
    near(trapezoid(lambda x:2*x,0,3,8),9,rel=1e-12)
    near(simpson(lambda x:x**3,0,2,8),4,rel=1e-12)
    exact=100*(-math.expm1(-0.15))/0.03
    near(a["analytic_continuous_pv"],exact,rel=1e-12)
    assert abs(a["trapezoid_40"]-exact)<abs(a["trapezoid_20"]-exact)
    assert abs(a["simpson_40"]-exact)<abs(a["simpson_20"]-exact)
    assert abs(a["simpson_40"]-exact)<abs(a["trapezoid_40"]-exact)
    near(continuous_cashflow_pv(100,0,5),500,rel=1e-12)
    rejects(ValueError,zero_price,-1)
    rejects(ValueError,forward_difference,lambda x:x,1,0)
    rejects(ValueError,central_difference,lambda x:x,1,1e-30)
    rejects(ValueError,simpson,lambda x:x,0,1,3)
    rejects(ValueError,trapezoid,lambda x:x,1,0,10)
    rejects(ValueError,trapezoid,lambda x:float("nan"),0,1,4)
    rejects(ValueError,continuous_cashflow_pv,-1,0.03,5)
    rejects(TypeError,finite,True,"value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    for exponent in range(-500,501,10):
        for sign in (-1,1):
            center=sign*2.0**exponent
            h=.625*math.ulp(center)
            assert center+h-center != center-(center-h)
            assert forward_difference(lambda q:q,center,h)==1
            assert central_difference(lambda q:q,center,h)==1
            assert second_difference(lambda q:q,center,h)==0
            def shifted(q: float) -> float:
                return (q-center)**2
            if exponent>=-400:
                assert central_difference(shifted,center,h)==0
                assert second_difference(shifted,center,h)==2
    assert zero_price(1,1e308,1100)==float(Fraction(1e308)/2**1100)>0
    rejects(ValueError,zero_price,1,1,1075)
    rejects(ValueError,zero_price,-.5,1,1024)
    assert len(a["step_study"])==3
    for method in ("trapezoid","simpson"):
        estimate=a["refinement"][method+"_estimate"]
        actual=a["refinement"][method+"_absolute_error"]
        assert math.isclose(estimate,actual,rel_tol=.005)
    with localcontext() as ctx:
        ctx.prec=100
        for rate in (-.2,-.03,-1e-12,0.,1e-12,.03,.2):
            for years in (.25,1.,5.,10.):
                rho,t=Decimal(rate),Decimal(years)
                pv=100*(1-(-rho*t).exp())/rho if rho else 100*t
                near(continuous_cashflow_pv(100,rate,years),float(pv),rel=2e-15,abs_=0)
    print("PASS: Section 18.7 independent analytic reference checks")

if __name__=="__main__":
    run()
