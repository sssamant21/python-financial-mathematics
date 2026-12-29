"""Independent analytic reference checks for Book 02 Section 18.6."""
import math
from decimal import Decimal, localcontext
from fractions import Fraction
from typing import Any, Callable

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_18_06 import (assessment,finite,nodes,piecewise_linear,
                           lagrange,discount_factor,financial_comparison)

def near(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-11,abs_tol=1e-12),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    a=assessment()
    near(a["linear_midpoint"],0.045)
    near(a["quadratic_interpolated"],1+1.5**2)
    near(a["extrapolated_rate"],0.055)
    for x,y in ((1,0.04),(3,0.05)):
        near(piecewise_linear((1,3),(0.04,0.05),x),y)
    for x in (0,1,2):
        near(lagrange((0,1,2),(1,2,5),x),1+x*x)
    f=a["financial"]
    d1=1/1.04
    d3=1/(1.05**3)
    near(f["discount_endpoints"][0],d1)
    near(f["discount_endpoints"][1],d3)
    near(f["discount_from_rate"],1/(1.045**2))
    near(f["discount_linear"],(d1+d3)/2)
    near(f["discount_log_linear"],math.sqrt(d1*d3))
    assert abs(f["discount_from_rate"]-f["discount_linear"])>1e-6
    assert abs(f["discount_log_linear"]-f["discount_linear"])>1e-6
    rejects(ValueError,piecewise_linear,(1,3),(0.04,0.05),4)
    rejects(ValueError,nodes,(1,1),(2,3))
    rejects(ValueError,nodes,(3,1),(2,3))
    rejects(ValueError,discount_factor,-1,2)
    rejects(ValueError,discount_factor,0.05,-1)
    rejects(TypeError,finite,True,"value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    assert a["curvature_example"]=={"truth":3.25,"linear":3.5,"bound":.25,"absolute_error":.25}
    for fn in (piecewise_linear,lagrange):
        for q in (-1.,3.):
            rejects(ValueError,fn,(0,1,2),(1,2,5),q)
            for flag in ("False",1,None):
                rejects(TypeError,fn,(0,1,2),(1,2,5),q,flag)
            assert fn((0,1,2),(1,2,5),q,True)==((0 if q==-1 else 8) if fn is piecewise_linear else 1+q*q)
        for knot in (0,1,2):
            assert fn((0,1,2),(1,2,5),knot)==1+knot*knot
    for k in range(9):
        h=2.0**(-k)
        for i in range(65):
            q=h*i/64
            truth=1+q*q
            line=piecewise_linear((0,h),(1,1+h*h),q)
            assert 0<=line-truth<=h*h/4
            if i==32:
                assert line-truth==h*h/4
            assert lagrange((0,h/2,h),(1,1+h*h/4,1+h*h),q)==truth
    for rate in (-.75,-.125,-1e-15,0.,1e-15,.04,.05,.25,1.):
        for years in (0,1,2,3,10,30,100):
            assert discount_factor(rate,years)==float(1/(1+Fraction(rate))**years)
    with localcontext() as ctx:
        ctx.prec=100
        one=1/Decimal("1.04")
        three=1/Decimal("1.05")**3
        for observed,ref in ((f["discount_from_rate"],1/Decimal("1.045")**2),
                             (f["discount_linear"],(one+three)/2),
                             (f["discount_log_linear"],(one*three).sqrt())):
            assert abs(Decimal(observed)-ref)<=2*Decimal(math.ulp(float(ref)))
    assert discount_factor(1,1074)==math.ulp(0.)
    rejects(ValueError,discount_factor,1,1075)
    rejects(ValueError,discount_factor,-.5,1024)
    rejects(ValueError,discount_factor,math.nan,1)
    print("PASS: Section 18.6 independent analytic reference checks")

if __name__=="__main__":
    run()
