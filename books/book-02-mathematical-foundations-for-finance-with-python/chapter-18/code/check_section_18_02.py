"""Independent analytic reference checks for Book 02 Section 18.2."""
import math
import sys
from decimal import Decimal, localcontext
from fractions import Fraction
from typing import Any, Callable

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_18_02 import (assessment,finite,growth_factor,growth_increment,
                           discount_change,annuity_present_value,decimal_cents)

def near(a: float,b: float,rel: float=1e-11,abs_: float=1e-13) -> None:
    assert math.isclose(a,b,rel_tol=rel,abs_tol=abs_),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    a=assessment()
    assert a["machine_epsilon"]==sys.float_info.epsilon==2**-52
    assert a["unit_roundoff"]==2**-53
    assert a["decimal_float_example"]!=0.3
    with localcontext() as ctx:
        ctx.prec=110
        for x in [1e-12]+[sign*2.0**-k for k in range(1,61) for sign in (-1,1)]:
            dx=Decimal(x)
            for key,observed,ref in (
                ("expm1_comparison",math.expm1(x),dx.exp()-1),
                ("log1p_comparison",math.log1p(x),(1+dx).ln())):
                assert abs(Decimal(observed)-ref)<=2*Decimal(math.ulp(float(ref)))
                if x==1e-12:
                    result=a["expm1_comparison"] if key=="expm1_comparison" else a["log1p_comparison"]
                    assert result["stable"]==observed
                    assert abs(Decimal(result["direct"])-ref)>abs(Decimal(observed)-ref)
    for r in (-.75,-.125,-1e-12,-2.0**-55,-1e-100,0.,1e-100,2.0**-55,1e-12,.05,.25,2.):
        base=1+Fraction(r)
        for n in (0,1,2,5,12,30):
            factor=base**n
            pv=sum((100/base**k for k in range(1,n+1)),Fraction(0))
            assert growth_factor(r,n)==float(factor)
            assert growth_increment(r,n)==float(factor-1)
            assert discount_change(r,n)==float(1/factor-1)
            assert annuity_present_value(100,r,n)==float(pv)
    for row in a["small_rate_examples"].values():
        assert row["direct"]==0 and row["reference"]!=0
        assert row["stable_absolute_error"]<=2*math.ulp(row["reference"])
        assert row["stable_absolute_error"]<row["direct_absolute_error"]
    near(growth_factor(0.05,2),1.1025)
    near(growth_increment(0.05,2),0.1025)
    near(discount_change(0.05,2),(1.05)**-2-1)
    assert a["builtin_sum"]==sum([1e16,1.0,-1e16])
    assert a["mixed_sum"]==sum([1e16,1,-1e16])
    near(annuity_present_value(100,0.05,12),
         sum(100/(1.05)**k for k in range(1,13)))
    near(annuity_present_value(100,0,12),1200)
    assert a["naive_sum"]==0
    assert a["accurate_sum"]==1
    assert Decimal(a["decimal_cents"])==Decimal("907.02")
    assert decimal_cents("1.005")=="1.00"
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,growth_factor,-1,2)
    rejects(ValueError,growth_increment,0.05,-1)
    rejects(ValueError,annuity_present_value,-1,0.05,12)
    rejects(TypeError,decimal_cents,0.1)
    rejects(ValueError,decimal_cents,"NaN")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 18.2 independent analytic reference checks")

if __name__=="__main__":
    run()
