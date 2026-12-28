"""Independent reference checks for Book 02 Section 15.3."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from itertools import product
from typing import ParamSpec
from section_15_03 import (assessment,future_value,total_differential,
                           scenario_change,polynomial_value,polynomial_differential)

P = ParamSpec("P")


def close(actual: float, expected: float) -> None:
    assert math.isclose(actual,expected,rel_tol=1e-12,abs_tol=1e-12),(actual,expected)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    with localcontext(Context(prec=90)):
        for values in product((100, 1000), (-0.05, 0, 0.05), (1, 2),
                              (-10, 0, 100), (-0.01, 0, 0.01), (-0.5, 0, 0.5)):
            p, r, t, dp, dr, dt = map(Decimal, values)
            growth = (r*t).exp()
            shocked = (p+dp)*((r+dr)*(t+dt)).exp()
            close(scenario_change(*values), float(shocked-p*growth))
            close(total_differential(*values), float(growth*(dp+p*(t*dr+r*dt))))
        tiny = scenario_change(1e-300, 690, 1, 0, 1e-30, 0)
        assert math.isclose(tiny, float(Decimal("1e-330")*Decimal(690).exp()), rel_tol=1e-12)
    close(polynomial_value(2, 1), 7)
    close(polynomial_differential(2, 1, 0.1, -0.05), -0.1)
    a=assessment()
    exp=math.exp(0.1)
    approximate=exp*(100+2000*0.01+50*0.5)
    exact=1100*math.exp(0.15)-1000*exp
    close(a["base_value"],1000*exp)
    close(a["shocked_value"],1100*math.exp(0.15))
    close(a["total_differential"],approximate)
    close(a["exact_scenario_change"],exact)
    close(a["path_derivative_at_zero"],approximate)
    close(a["linearization_error_exact_minus_approximate"],exact-approximate)
    close(a["discounted_differential"], 55*math.exp(-0.1))
    close(a["discounted_path_derivative_at_zero"], a["discounted_differential"])
    close(a["discounted_exact_change"], 1100*math.exp(-0.15)-1000*math.exp(-0.1))
    close(a["polynomial_exact_change"]-a["polynomial_differential"], -0.003)
    close(a["polynomial_differential"],-0.1)
    close(a["polynomial_exact_change"],-0.103)
    close(total_differential(1000,0.05,2,0,0,0),0)
    close(scenario_change(1000,0.05,2,0,0,0),0)
    rejects(ValueError,future_value,-1,0.05,2)
    rejects(ValueError,scenario_change,1000,0.05,2,-1100,0,0)
    rejects(ValueError,scenario_change,1000,0.05,2,0,0,-3)
    rejects(TypeError,total_differential,True,0.05,2,100,0.01,0.5)
    rejects(ValueError,total_differential,1000,float("nan"),2,100,0.01,0.5)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 15.3 independent reference checks")

if __name__=="__main__":
    run()
