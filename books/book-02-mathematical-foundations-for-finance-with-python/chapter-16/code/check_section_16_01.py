"""Independent analytic reference checks for Book 02 Section 16.1."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from itertools import product
from typing import ParamSpec
from section_16_01 import (assessment,model_price,residual,loss,gradient,hessian,
                           analytic_minimizer,shared_minimizer,weighted_loss,two_variable_objective)

P = ParamSpec("P")

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-8),(a,b)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    with localcontext() as ctx:
        ctx.prec = 90
        for y1, y2, w1, w2 in product((800,1000,1080,1200), (900,1000,1140,1300),
                                       (1,2,7), (1,3,5)):
            targets = (y1,y2)
            weights = (w1,w2)
            fit = shared_minimizer(targets, weights)
            mean = Decimal(w1*y1+w2*y2)/(w1+w2)
            assert fit == float((mean-1000)/2000)
            assert fit == shared_minimizer(targets, (100*w1,100*w2))
            expected = Decimal(w1*w2)*(y1-y2)**2/(w1+w2)
            minimum = weighted_loss((fit,fit),targets,weights)
            close(minimum, float(expected))
            for delta in (-0.001,0.001):
                moved = weighted_loss((fit+delta,fit+delta),targets,weights)
                close(moved-minimum, 4*(w1+w2))
    rejects(ValueError, shared_minimizer, (), ())
    rejects(ValueError, shared_minimizer, (1100,), (-1,))
    rejects(ValueError, shared_minimizer, (1100,), (1,2))
    rejects(TypeError, shared_minimizer, (1100,), (True,))
    rejects(ValueError, shared_minimizer, (float("inf"),), (1,))
    assert model_price(math.nextafter(-0.5,0)) == 2000*(math.nextafter(-0.5,0)+0.5)
    a=assessment()
    close(a["shared_rate"],0.06)
    close(a["shared_loss"],2400)
    close(model_price(0.05),1100)
    close(residual(0.04),-20)
    close(residual(0.06),20)
    close(a["optimal_rate"],0.05)
    close(a["optimal_loss"],0)
    close(a["loss_at_004"],400)
    close(a["loss_at_006"],400)
    close(a["gradient_at_optimum"],0)
    close(a["hessian"],8_000_000)
    close(analytic_minimizer(1200),0.1)
    close(loss(0.1,1200),0)
    close(two_variable_objective(2,3,2,3),0)
    close(two_variable_objective(3,4,2,3),5)
    close(a["weighted_reference_loss"],1200)
    h=1e-6
    close((loss(0.04+h)-loss(0.04-h))/(2*h),gradient(0.04))
    rejects(TypeError,loss,True)
    rejects(ValueError,loss,float("nan"))
    rejects(ValueError,weighted_loss,(0.05,),(1100,),(0,))
    rejects(ValueError,weighted_loss,(0.05,),(1100,1100),(1,))
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 16.1 independent reference checks")

if __name__=="__main__":
    run()
