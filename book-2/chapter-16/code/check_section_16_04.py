"""Independent analytic reference checks for Book 02 Section 16.4."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_16_04 import (assessment,convex_combination,quadratic,quartic,
                           nonconvex,convexity_gap,portfolio_variance,
                           portfolio_gradient,portfolio_hessian,
                           covariance_determinant,weighted_linear_loss,
                           weighted_linear_hessian,centered_second_difference)

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-8,abs_tol=1e-7),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_gaps() -> None:
    points = [-2., -1., -0.5, 0., 0.5, math.nextafter(1.,0.), 1., 2.]
    for x, y, t in product(points, points, (0., 0.1, 0.5, 0.75, 1.)):
        u, v, w = Fraction(x), Fraction(y), Fraction(t)
        z = w*u + (1-w)*v
        assert convex_combination(x,y,t) == float(z)
        g2 = w*u**2 + (1-w)*v**2 - z**2
        g4 = w*u**4 + (1-w)*v**4 - z**4
        assert convexity_gap(quadratic,x,y,t) == float(g2)
        assert convexity_gap(quartic,x,y,t) == float(g4)
        assert convexity_gap(nonconvex,x,y,t) == float(g2-g4)
    assert convexity_gap(nonconvex,0,1,0.5) == -3/16
    rejects(ValueError, quartic, 1e100)
    rejects(ValueError, nonconvex, 1e100)

def run() -> None:
    check_gaps()
    a=assessment()
    close(a["convex_combination"],1.5)
    close(a["quadratic_gap"],4)
    close(convexity_gap(quadratic,0,2,0.5),1)
    close(convexity_gap(quartic,-1,1,0.5),1)
    close(a["quartic_second_derivative_at_zero"],0)
    close(a["nonconvex_second_derivative_at_one"],-10)
    close(nonconvex(1),0)
    u, v = a["budget_weights"]
    assert (u,v) == (8/11,3/11)
    close(a["budget_minimum_variance"],7/220)
    gx, gy = portfolio_gradient(u,v)
    close(gx,gy)
    assert portfolio_hessian() == a["portfolio_hessian"]
    assert covariance_determinant() == 0.0035
    for i in range(101):
        x = i/100
        expected = 7/220 + 0.11*(x-8/11)**2
        assert math.isclose(portfolio_variance(x,1-x),expected,rel_tol=1e-14)
    close(a["portfolio_variance"],0.0336)
    close(a["portfolio_gradient"][0],0.056)
    close(a["portfolio_gradient"][1],0.084)
    assert a["portfolio_hessian"]==((0.08,0.02),(0.02,0.18))
    close(a["covariance_determinant"],0.0035)
    close(weighted_linear_loss(2,-1),0)
    close(weighted_linear_loss(3,0),1.5)
    assert weighted_linear_hessian()==((1.0,0.0),(0.0,2.0))
    close(a["quadratic_second_derivative_numeric"],2)
    assert math.isclose(centered_second_difference(quartic,0),2e-8,rel_tol=1e-14)
    rejects(ValueError,convex_combination,0,1,1.1)
    rejects(TypeError,quadratic,True)
    rejects(ValueError,portfolio_variance,float("nan"),0.5)
    rejects(ValueError,centered_second_difference,quadratic,1,0)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 16.4 independent reference checks")

if __name__=="__main__":
    run()
