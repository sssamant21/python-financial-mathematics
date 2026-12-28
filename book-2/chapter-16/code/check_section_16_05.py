"""Independent analytic reference checks for Book 02 Section 16.5."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from itertools import product

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_16_05 import (assessment,finite,normalized_loss,normalized_gradient,
                           quadratic_loss,quadratic_gradient,gradient_descent,
                           armijo_step)

def close(a: float, b: float, rel: float = 1e-9, abs_: float = 1e-9) -> None:
    assert math.isclose(a,b,rel_tol=rel,abs_tol=abs_),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_paths() -> None:
    # Dyadic inputs keep the first eight updates exactly representable.
    for a, x0, scale in product((0.5, 1., 2., 8.), (-2., 0., 1.),
                                (0.25, 0.5, 1., 1.5, 2., 2.5)):
        result = gradient_descent(x0, lambda x: quadratic_loss(x,a,0.5),
                                  lambda x: quadratic_gradient(x,a,0.5),
                                  step=scale/a, tolerance=0, max_iterations=8)
        assert result["iterations"] == (1 if scale == 1 else 8)
        assert result["status"] == ("gradient_tolerance" if scale == 1 else "max_iterations")
        for k, row in enumerate(result["history"]):
            error = (x0-0.5)*(1-scale)**k
            assert row["iteration"] == k and row["x"] == 0.5+error
            assert row["objective"] == a*error**2/2 and row["gradient"] == a*error
            assert row["step_norm"] == (abs(row["x"]-result["history"][k-1]["x"]) if k else 0)

def run() -> None:
    check_paths()
    with localcontext() as ctx:
        ctx.prec = 100
        for x, curvature in ((1e200,1e-200),(1e100,math.ulp(0.0))):
            decimal_loss = Decimal(curvature)*Decimal(x)**2/2
            assert quadratic_loss(x,curvature,0) == float(decimal_loss)
        assert quadratic_gradient(1e308,1e-308,-1e308) == float(2*Decimal(1e308)*Decimal(1e-308))
    rejects(ValueError, quadratic_loss, 1e308)
    rejects(ValueError, quadratic_gradient, 0.25, math.ulp(0.0), 0)
    rejects(ValueError, quadratic_loss, 1e-200, 1, 0)
    rejects(ValueError, gradient_descent, 0, normalized_loss, lambda x: math.nan)
    assert gradient_descent(1,normalized_loss,normalized_gradient,step=1e-30)["status"] == "stagnation"
    a=assessment()
    assert a["iterations"] == 27
    assert 0.1*2**-27 <= 1e-9 < 0.1*2**-26
    assert a["armijo"]["step"] == 0.5 and a["armijo"]["backtracks"] == 1
    for x,expected in zip(a["first_five_rates"],
                          (0,0.025,0.0375,0.04375,0.046875)):
        close(x,expected)
    close(a["optimal_rate"],0.05)
    close(a["final_rate"],0.05,abs_=1e-8)
    assert a["status"]=="gradient_tolerance"
    close(a["final_loss"],0,abs_=1e-14)
    close(normalized_gradient(0),-0.1)
    close(normalized_loss(0),0.0025)
    close(quadratic_loss(0),0.0025)
    close(quadratic_gradient(0),-0.1)
    one=gradient_descent(0,normalized_loss,normalized_gradient,step=0.5)
    close(one["x"],0.05)
    assert one["iterations"]==1
    oscillating=gradient_descent(0,normalized_loss,normalized_gradient,
                                 step=1.0,tolerance=0,max_iterations=4)
    close(oscillating["x"],0)
    assert oscillating["status"]=="max_iterations"
    diverging=gradient_descent(0,normalized_loss,normalized_gradient,
                               step=1.25,tolerance=0,max_iterations=3)
    assert abs(diverging["x"]-0.05)>0.05
    assert a["armijo"]["status"]=="accepted"
    assert a["armijo"]["new_objective"]<normalized_loss(0)
    stagnant=armijo_step(1.0,lambda x:x,lambda x:1,initial_step=1e-20)
    assert stagnant["status"]=="stagnation" and stagnant["new_x"]==1.0
    flat=armijo_step(1.0,lambda x:1.0,lambda x:1,initial_step=0.1,max_backtracks=2)
    assert flat["status"]=="line_search_failed"
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,gradient_descent,0,normalized_loss,normalized_gradient,step=0)
    rejects(ValueError,gradient_descent,0,normalized_loss,normalized_gradient,max_iterations=0)
    rejects(ValueError,armijo_step,0,normalized_loss,normalized_gradient,shrink=1)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 16.5 independent reference checks")

if __name__=="__main__":
    run()
