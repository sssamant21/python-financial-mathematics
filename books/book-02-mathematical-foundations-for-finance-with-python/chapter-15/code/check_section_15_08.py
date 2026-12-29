"""Independent analytic reference checks for Book 02 Section 15.8."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from itertools import product
from typing import ParamSpec
from section_15_08 import (assessment,future_value,iso_value_slope,
                           exact_unchanged_value_time,portfolio_variance,
                           portfolio_gradient,iso_variance_slope,
                           fully_invested_derivative)

P = ParamSpec("P")

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-9),(a,b)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    assert portfolio_gradient(45, -5) == (3.5, 0.0)
    rejects(ValueError, iso_variance_slope, 45, -5)
    rejects(ValueError, iso_variance_slope, 0, 0)
    rejects(ValueError, iso_value_slope, 1e308, 1e-150)
    assert exact_unchanged_value_time(0, 2, 0.05) == 0
    rejects(ValueError, exact_unchanged_value_time, 0, 2, 0)
    with localcontext() as ctx:
        ctx.prec = 90
        for r, t, ratio in product((-0.2, -0.05, 0.01, 0.05, 0.2),
                                   (0, 0.25, 1, 2, 5, 10), (-0.75, -0.1, 0, 0.1, 1)):
            shock = r*ratio
            maturity = exact_unchanged_value_time(r, t, shock)
            expected = Decimal(r)*Decimal(t)/Decimal(r+shock)
            assert maturity == float(expected)
            assert math.isclose(future_value(1000,r+shock,maturity), future_value(1000,r,t),
                                rel_tol=1e-14)
        def q(x: Decimal, y: Decimal) -> Decimal:
            return (4*x*x + 2*x*y + 9*y*y)/100
        step = Decimal("1e-12")
        for i in range(-50, 151):
            w = i/100
            x, y = Decimal(w), Decimal(1-w)
            dx = (q(x+step,y)-q(x-step,y))/(2*step)
            dy = (q(x,y+step)-q(x,y-step))/(2*step)
            assert portfolio_gradient(w,1-w) == (float(dx),float(dy))
            assert math.isclose(fully_invested_derivative(w,1-w), float(dx-dy), rel_tol=1e-14)
            assert math.isclose(iso_variance_slope(w,1-w), float(-dx/dy), rel_tol=1e-14)
    a=assessment()
    close(a["base_future_value"],1000*math.exp(0.1))
    close(a["iso_value_slope"],-40)
    close(a["linear_time_adjustment"],-0.04)
    close(a["linear_adjusted_value"], 1000*math.exp(0.09996))
    close(a["exact_adjusted_maturity"],0.1/0.051)
    close(a["exact_time_adjustment"],0.1/0.051-2)
    close(a["revalued_future_value"],1000*math.exp(0.1))
    close(a["portfolio_variance"],0.0336)
    close(a["portfolio_gradient"][0],0.056)
    close(a["portfolio_gradient"][1],0.084)
    close(a["unconstrained_iso_variance_slope"],-2/3)
    close(a["fully_invested_derivative"],-0.028)
    h=1e-6
    fd=(portfolio_variance(0.6+h,0.4-h)-
        portfolio_variance(0.6-h,0.4+h))/(2*h)
    close(fd,a["fully_invested_derivative"])
    rejects(ValueError,iso_value_slope,0,2)
    rejects(ValueError,exact_unchanged_value_time,0.05,2,-0.05)
    rejects(ValueError,fully_invested_derivative,0.6,0.3)
    rejects(ValueError,future_value,0,0.05,2)
    rejects(TypeError,portfolio_variance,True,0.4)
    rejects(ValueError,portfolio_gradient,float("nan"),0.4)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 15.8 independent reference checks")

if __name__=="__main__":
    run()
