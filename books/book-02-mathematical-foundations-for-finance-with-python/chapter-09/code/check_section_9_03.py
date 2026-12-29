"""Independent reference checks for Section 9.3."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_9_03 import (
    finite, linear_taylor, compare_change, discount_value,
    discount_shock, discount_step_ladder, revenue, revenue_derivative)

def close(a: float, b: float, rel_tol: float = 1e-9, abs_tol: float = 1e-8) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    close(linear_taylor(9,6,0.2),10.2)
    for h in (-0.2,-0.1,0,0.1,0.2):
        result=compare_change(lambda x:x*x,lambda x:2*x,3,h)
        close(result["linear_value"],9+6*h)
        close(result["signed_error"],h*h)
    for h in (0.01,0.005,0.001,0.0001,-0.001):
        result=discount_shock(10000,5,0.04,h)
        v=10000*math.exp(-0.2)
        close(result["baseline_value"],v)
        close(result["exact_change"],v*math.expm1(-5*h))
        close(result["linear_change"],-5*v*h)
        assert result["signed_error"]>=0
        close(result["absolute_error"],result["signed_error"])
    ladder=discount_step_ladder(10000,5,0.04,(0.01,0.005,0.001))
    assert len(ladder)==3
    ratio=ladder[0]["absolute_error"]/ladder[1]["absolute_error"]
    assert 3.9<ratio<4.1
    close(discount_value(10000,5,0.04),10000*math.exp(-0.2))
    revenue_result=compare_change(revenue,revenue_derivative,100,5)
    close(revenue_result["linear_value"],3100)
    close(revenue_result["exact_change"],97.5)
    close(revenue_result["signed_error"],-2.5)
    assert compare_change(lambda x:x,lambda x:1,2,0)["relative_change_error"] is None
    rejects(ValueError,discount_value,0,5,0.04)
    rejects(ValueError,discount_value,1000,-1,0.04)
    rejects(ValueError,revenue,-1)
    rejects(TypeError,compare_change,3,lambda x:x,1,0.1)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    for q in range(401):
        assert revenue(q) == float(4000-Fraction((q-200)**2, 10))
        assert revenue_derivative(q) == float(Fraction(200-q, 5))
    # Compare against direct repricing and a bound valid over each full interval.
    with localcontext(Context(prec=100)):
        for rate in (-.02, 0., .04):
            for term in (0, 1, 5):
                base = 10000/(Decimal(rate)*term).exp()
                for step in (-.01, -.001, 0., 1e-20, .001, .01):
                    bump = Decimal(step)
                    end = 10000/((Decimal(rate)+bump)*term).exp()
                    delta = end-base
                    linear = -term*base*bump
                    error = delta-linear
                    assert 0 <= error <= max(base,end)*term**2*bump**2/2
                    row = discount_shock(10000,term,rate,step)
                    for actual, expected in (
                        (row["baseline_value"],base), (row["exact_change"],delta),
                        (row["linear_change"],linear), (row["linear_value"],base+linear),
                        (row["signed_error"],error), (row["absolute_error"],abs(error)),
                    ):
                        close(actual, float(expected), 2e-15, 0)
                    relative = row["relative_change_error"]
                    if delta == 0:
                        assert relative is None
                    else:
                        assert relative is not None
                        close(relative, float(error/abs(delta)), 2e-15, 0)
    example = discount_shock(10000,5,.04,.001)
    assert format(example["exact_change"], ".6f") == "-40.834367"
    assert format(example["signed_error"], ".6f") == "0.102171"
    steps = discount_step_ladder(10000,5,.04,(.01,.005,.0025,.00125))
    ratios = [a["absolute_error"]/b["absolute_error"] for a,b in zip(steps,steps[1:])]
    assert 3.9 < ratios[0] < ratios[1] < ratios[2] < 4
    print("PASS: Section 9.3 reference checks")

if __name__=="__main__":
    run()
