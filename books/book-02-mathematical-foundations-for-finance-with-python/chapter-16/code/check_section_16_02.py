"""Independent analytic reference checks for Book 02 Section 16.2."""
import math
from collections.abc import Callable
from fractions import Fraction

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_16_02 import (assessment,scalar_quadratic,scalar_gradient,cubic,
                           saddle,separable,separable_gradient,coupled_loss,
                           coupled_gradient,financial_loss,financial_gradient,
                           financial_optimum,centered_difference)

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-7),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    a=assessment()
    close(a["scalar_stationary_point"],3)
    close(a["scalar_minimum_value"],5)
    close(a["scalar_gradient_at_optimum"],0)
    close(scalar_quadratic(2),6)
    close(scalar_gradient(2),-2)
    close(cubic(-0.1),-0.001)
    close(cubic(0.1),0.001)
    close(saddle(1,0),1)
    close(saddle(0,1),-1)
    close(separable(1,-2),0)
    close(separable_gradient(1,-2)[0],0)
    close(separable_gradient(1,-2)[1],0)
    close(coupled_loss(2,1),0)
    close(coupled_gradient(2,1)[0],0)
    close(coupled_gradient(2,1)[1],0)
    close(coupled_loss(0,0),10)
    close(financial_optimum(),0.05)
    error = 2000 * Fraction(0.05) - 100
    assert financial_loss(0.05) == float(error**2)
    assert financial_gradient(0.05) == float(4000 * error)
    assert 0 < a["financial_gradient_at_optimum"] < 1e-10
    assert 0 < a["financial_loss_at_optimum"] < 1e-28
    close(financial_loss(0.04),400)
    close(financial_gradient(0.04),-80000)
    close(a["financial_gradient_finite_difference"],-80000)
    close(centered_difference(scalar_quadratic,2),-2)
    # Differentiate the original residuals before simplifying the loss.
    for i in range(-8, 9):
        for j in range(-8, 9):
            x, y = i / 2, j / 2
            u, v = x + y - 3, x - y - 1
            gx, gy = coupled_gradient(x, y)
            assert coupled_loss(x, y) == u*u + v*v
            assert (gx, gy) == (2*(u+v), 2*(u-v))
            assert ((gx, gy) == (0, 0)) == ((x, y) == (2, 1))
            h = 1/16
            assert centered_difference(lambda t: coupled_loss(t, y), x, h) == gx
            assert centered_difference(lambda t: coupled_loss(x, t), y, h) == gy
    rejects(ValueError, scalar_quadratic, 1e200)
    rejects(ValueError, separable, 0, 1e200)
    rejects(TypeError,scalar_quadratic,True)
    rejects(ValueError,financial_loss,float("nan"))
    rejects(ValueError,centered_difference,scalar_quadratic,2,0)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 16.2 independent reference checks")

if __name__=="__main__":
    run()
