"""Independent reference checks for Section 9.2."""
import math
from collections.abc import Callable
from fractions import Fraction
from section_9_01 import discounted_sensitivity

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_9_02 import (
    finite, point_elasticity, arc_elasticity, constant_elasticity_demand,
    linear_demand, income_elasticity, discounted_rate_elasticity,
    centered_elasticity)

def close(actual: float, expected: float, rel_tol: float = 1e-7, abs_tol: float = 1e-8) -> None:
    assert math.isclose(actual,expected,rel_tol=rel_tol,abs_tol=abs_tol),(actual,expected)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    close(point_elasticity(2,8,12),3)
    for p in (1,5,10,20,100):
        result=constant_elasticity_demand(p)
        close(result["quantity"],400*p**-1.5)
        close(result["elasticity"],-1.5)
        close(centered_elasticity(lambda z:400*z**-1.5,p,1e-4),-1.5,rel_tol=1e-7)
    for p,expected in ((10,-0.25),(25,-1),(40,-4)):
        result=linear_demand(p)
        close(result["elasticity"],expected)
        close(result["revenue_derivative"],100-4*p)
    assert linear_demand(10)["revenue_derivative"]>0
    close(linear_demand(25)["revenue_derivative"],0)
    assert linear_demand(40)["revenue_derivative"]<0
    close(income_elasticity(50000),0.7)
    close(discounted_rate_elasticity(0.04,5),-0.2)
    close(arc_elasticity(10,12,80,70),-11/15)
    close(arc_elasticity(12,10,70,80),-11/15)
    rejects(ValueError,point_elasticity,0,10,1)
    rejects(ValueError,point_elasticity,1,0,1)
    rejects(ValueError,arc_elasticity,10,10,80,70)
    rejects(ValueError,arc_elasticity,10,12,-10,10)
    rejects(ValueError,linear_demand,50)
    rejects(ValueError,constant_elasticity_demand,0)
    rejects(ValueError,discounted_rate_elasticity,0,5)
    rejects(ValueError,centered_elasticity,lambda x:x*x,1,0)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    # For affine demand the midpoint arc equals point elasticity at the midpoint.
    for left in range(1, 50):
        model = linear_demand(left)
        assert model["elasticity"] == float(Fraction(-left, 50-left))
        assert model["revenue"] == 1250 - 2*(left-25)**2
        assert model["revenue_derivative"] == -4*(left-25)
        for right in range(left+1, 50):
            q1, q2 = 100-2*left, 100-2*right
            expected_arc = float(Fraction(-(left+right), 100-left-right))
            assert arc_elasticity(left, right, q1, q2) == expected_arc
            assert arc_elasticity(right, left, q2, q1) == expected_arc
    rejects(ValueError, arc_elasticity, -1, 1, 4, 2)
    for rate in (-.02, .04, .12):
        for years in (0, 1, 5, 10):
            assert discounted_rate_elasticity(rate, years) == discounted_sensitivity(10000, rate, years)["elasticity"]
    assert discounted_sensitivity(10000, 0, 5)["elasticity"] == 0
    for price in (1, 5, 20):
        case = constant_elasticity_demand(price, 500, -2)
        assert case["quantity"] == float(Fraction(500, price**2))
        assert case["derivative"] == float(Fraction(-1000, price**3))
        assert case["elasticity"] == -2
    for step in (1., .1, .01, .001):
        estimate = centered_elasticity(lambda z: 500/(z*z), 20, step)
        # Exact centered formula for inverse-square demand.
        target = -2/(1-(step/20)**2)**2
        close(estimate, target, rel_tol=1e-11, abs_tol=0)
    print("PASS: Section 9.2 reference checks")

if __name__=="__main__":
    run()
