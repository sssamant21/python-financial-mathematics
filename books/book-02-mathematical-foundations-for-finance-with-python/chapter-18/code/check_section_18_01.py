"""Independent analytic reference checks for Book 02 Section 18.1."""
import math
from decimal import Decimal, localcontext
from fractions import Fraction
from typing import Any, Callable

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_18_01 import (assessment,finite,present_value,errors,
                           exponential_approximation,cancellation_demo,money_cents)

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
    reference=1000/1.1025
    near(a["present_value_reference"],reference)
    near(present_value(1000,0.05,2),reference)
    near(a["period_specification_error"]["estimate"],1000/(1.05**3))
    near(a["rate_unit_error"]["estimate"],1000/36)
    assert a["period_specification_error"]["errors"]["absolute"]>0
    assert a["rate_unit_error"]["errors"]["absolute"]>0
    e=errors(100,101)
    near(e["absolute"],1)
    assert e["relative"] == 0.01
    assert errors(0,1)["relative"] is None
    exp=a["approximation"]
    with localcontext() as ctx:
        ctx.prec=100
        true_exp=Decimal("0.1").exp()
        assert round(true_exp,9)==Decimal("1.105170918")
        assert round(true_exp-Decimal("1.1"),9)==Decimal("0.005170918")
        assert abs(Decimal(exp["exact"])-Decimal(0.1).exp()) <= Decimal(math.ulp(exp["exact"]))
        for sign in (-1,1):
            for k in range(1,61):
                x=sign*2.0**(-k)
                expected=Decimal(x).exp()-1
                actual=cancellation_demo(x)
                assert abs(Decimal(actual["stable"])-expected)<=2*Decimal(math.ulp(float(expected)))
                if k>=55:
                    assert actual["direct"]==0 and actual["stable"]!=0

    near(exp["first_order"],1.1)
    assert abs(exp["error"]["absolute"]-float(true_exp-Decimal("1.1"))) < 3e-16
    cancellation=cancellation_demo(1e-12)
    assert abs(cancellation["stable"]-1.0000000000005e-12) <= math.ulp(1e-12)
    assert abs(cancellation["direct"]-cancellation["stable"])>0
    assert a["binary_float_example"]!=0.3
    assert Decimal(a["rounded_cents"])==Decimal("907.03")
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,present_value,1000,-1,2)
    rejects(ValueError,present_value,1000,0.05,-1)
    assert not a["runtime_certified"]
    assert not a["independent_review_completed"]
    pv=Fraction(400000,441)
    for item, benchmark in (
        (a["period_specification_error"],Fraction(8000000,9261)),
        (a["rate_unit_error"],Fraction(1000,36)),
        (a["simple_interest_model_error"],Fraction(10000,11)),
        (a["discount_truncation_error"],Fraction(900))):
        assert abs(item["estimate"]-float(benchmark))<=math.ulp(float(benchmark))
        assert abs(item["errors"]["absolute"]-float(abs(benchmark-pv)))<3e-13
        rel=item["errors"]["relative"]
        assert rel is not None and abs(rel-float(abs(benchmark-pv)/pv))<5e-16
    for amount in (0.,1e-120,1.,1000.,1e120):
        for rate in (-.75,-.125,-1e-15,0.,1e-15,.05,.25,5.):
            for years in (0,1,2,3,10,30,100):
                exact_pv=Fraction(amount)/(1+Fraction(rate))**years
                assert present_value(amount,rate,years)==float(exact_pv)
    assert money_cents(2.685)=="2.68" and money_cents(2.695)=="2.70"
    assert errors(-4,-3)["relative"]==0.25
    assert errors(0,0)["relative"] is None
    rejects(ValueError,present_value,1,math.nan,2)
    rejects(ValueError,present_value,-1,.05,2)
    rejects(ValueError,errors,math.inf,1.)
    print("PASS: Section 18.1 independent analytic reference checks")

if __name__=="__main__":
    run()
