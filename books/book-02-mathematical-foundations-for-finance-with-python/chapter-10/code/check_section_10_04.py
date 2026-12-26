"""Independent reference checks for Section 10.4."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")

from section_10_04 import (finite, exponential_growth_integral, discount_integral,
                           time_weighted_discount_integral, linear_cashflow_pv,
                           midpoint_reference, phi, assessment)

def close(a: float,b: float,rel_tol: float=1e-8,abs_tol: float=1e-8) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception],fn: Callable[...,object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    close(exponential_growth_integral(500,0,2),1000)
    close(exponential_growth_integral(500,0.02,2),500*math.expm1(0.04)/0.02)
    close(discount_integral(0,2),2)
    close(time_weighted_discount_integral(0,2),2)
    close(phi(0),0.5)
    close(phi(0.04),midpoint_reference(lambda s:s*math.exp(-0.04*s),0,1,10000),
          rel_tol=1e-8)
    for rate in (-0.05,-0.01,0,1e-12,1e-7,0.01,0.04,0.1):
        t=2
        exact=linear_cashflow_pv(1000,100,rate,t)
        numeric=midpoint_reference(lambda x:(1000+100*x)*math.exp(-rate*x),0,t,5000)
        close(exact,numeric,rel_tol=2e-8)
        close(discount_integral(rate,t),
              midpoint_reference(lambda x:math.exp(-rate*x),0,t,5000),
              rel_tol=2e-8)
        close(time_weighted_discount_integral(rate,t),
              midpoint_reference(lambda x:x*math.exp(-rate*x),0,t,5000),
              rel_tol=2e-8)
    close(linear_cashflow_pv(1000,100,0,2),2200)
    close(linear_cashflow_pv(1000,100,0.04,0),0)
    report=assessment()
    assert len(report["scenarios"])==5
    assert not report["runtime_certified"]
    assert not report["independent_review_completed"]
    rejects(ValueError,discount_integral,0.04,-1)
    rejects(ValueError,midpoint_reference,lambda t:t,0,1,0)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    assert exponential_growth_integral(0,1e308,1e308)==0
    close(exponential_growth_integral(1e308,-1,2),8.646647167633873e307)
    close(exponential_growth_integral(-1e308,-1,2),-8.646647167633873e307)
    close(exponential_growth_integral(1e-300,1,1000),1.970071114017047e134)
    assert exponential_growth_integral(1e308,-1e308,1e308)==1
    close(discount_integral(1e308,1e308),1e-308,abs_tol=0)
    rejects(ValueError,exponential_growth_integral,1,1,1000)
    close(phi(-710),3.142039851633908e+305,abs_tol=0)
    close(phi(-716),1.2569819458368153e+308,abs_tol=0)
    close(time_weighted_discount_integral(-1e308,1e-305),1.9681010429030442e-179,abs_tol=0)
    close(time_weighted_discount_integral(1,1e200),1)
    assert time_weighted_discount_integral(1e200,1e200)==0
    assert time_weighted_discount_integral(1e308,1e308)==0
    close(time_weighted_discount_integral(0,1.5e154),1.125e308)
    rejects(ValueError,phi,-717)
    rejects(ValueError,time_weighted_discount_integral,-1,720)
    assert linear_cashflow_pv(-1e308,1e308,0,2)==0
    close(linear_cashflow_pv(1e-308,0,0,1e308),1)
    close(linear_cashflow_pv(0,1e-308,0,1e200),5e91)
    close(linear_cashflow_pv(0,1e-300,-1,1000),1.96810104290303e+137,abs_tol=0)
    close(linear_cashflow_pv(1e-300,1e-300,-1,1000),1.970071114017047e+137,abs_tol=0)
    assert linear_cashflow_pv(0,0,-1e308,1e308)==0
    assert linear_cashflow_pv(-11999,2,-2,6000)==6000
    calls: list[float] = []
    def record(t: float) -> float:
        calls.append(t)
        return 1.
    assert midpoint_reference(record,1,1,3)==0
    assert calls==[]
    assert midpoint_reference(lambda t:math.ulp(0.0),0,1,2)==math.ulp(0.0)
    assert midpoint_reference(lambda t:1e308 if t<2 else -1e308,0,4,2)==0
    rejects(ValueError,midpoint_reference,lambda t:1e308,0,4,4)
    calls=[]
    rejects(ValueError,midpoint_reference,record,1,math.nextafter(1,2),2)
    assert calls==[]
    rejects(ValueError,midpoint_reference,lambda t:1,0,math.ulp(0.0),2)
    # Integrate the exponential series term by term on [0, 2].
    rates = [-.01,0.,.01,.04,.08]
    assert [row["rate"] for row in report["scenarios"]] == rates
    bound = (1200*.08**2+200*.08)*math.exp(.02)*8/(24*1000**2)
    assert bound < 1e-5
    for row in report["scenarios"]:
        gap = abs(row["present_value"]-row["midpoint_reference"])
        assert row["absolute_difference"] == gap <= bound
    with localcontext() as ctx:
        ctx.prec = 100
        for r in rates + [-1e-15,1e-15,-.05,.05,math.nextafter(.05,0.),math.nextafter(.05,1.)]:
            term = Decimal(1)
            i0 = j = Decimal(0)
            for k in range(80):
                i0 += 2*term/(k+1)
                j += 4*term/(k+2)
                term *= -2*Decimal(r)/(k+1)
            assert discount_integral(r,2) == float(i0)
            assert time_weighted_discount_integral(r,2) == float(j)
            assert phi(2*r) == float(j/4)
            for a,b in ((1000,100),(-100,100),(1,-2)):
                assert linear_cashflow_pv(a,b,r,2) == float(a*i0+b*j)
    print("PASS: Section 10.4 independent reference checks")

if __name__=="__main__":
    run()
