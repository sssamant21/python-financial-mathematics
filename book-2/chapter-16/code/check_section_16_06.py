"""Independent analytic reference checks for Book 02 Section 16.6."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_16_06 import (assessment,finite,loss,gradient,hessian,newton_step,
                           newton_solve,scalar_secant_curvature,quasi_newton_step)

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_inverse_bfgs() -> None:
    # Exact two-dimensional examples of the printed formula, with M = I.
    for u,v in product(range(-3,4), repeat=2):
        if (u,v) == (0,0):
            continue
        s = (u,v)
        for a,b,c in ((4,0,6),(2,1,3),(3,-2,2)):
            y = (a*u+b*v,b*u+c*v)
            rho = Fraction(1,u*y[0]+v*y[1])
            idx = range(2)
            left = [[int(i==j)-rho*s[i]*y[j] for j in idx] for i in idx]
            m = [[sum(left[i][k]*left[j][k] for k in idx)+rho*s[i]*s[j]
                  for j in idx] for i in idx]
            assert m[0][1] == m[1][0] and m[0][0] > 0
            assert m[0][0]*m[1][1] > m[0][1]**2
            for i in idx:
                assert sum(m[i][j]*y[j] for j in idx) == s[i]

def run() -> None:
    check_inverse_bfgs()
    # Gradient stopping alone can accept the maximum of -x².
    stationary = newton_solve(0, lambda x:-2*x, lambda x:-2)
    assert stationary["status"] == "gradient_tolerance" and stationary["iterations"] == 0
    rejects(ValueError, newton_solve, 1, lambda x:-2*x, lambda x:-2)
    rejects(ValueError, newton_solve, 1, lambda x:1, lambda x:0)
    stalled = newton_solve(1e20,lambda x:1,lambda x:1)
    assert stalled["status"] == "stagnation" and stalled["iterations"] == 0
    limited = newton_solve(1,lambda x:4*x**3,lambda x:12*x*x,max_iterations=1)
    assert limited["status"] == "max_iterations" and limited["iterations"] == 1
    assert limited["x"] == 2/3
    assert newton_solve(0,gradient,hessian,max_iterations=1)["status"] == "gradient_tolerance"
    rejects(ValueError,loss,1e200)
    # Positive curvature can still lead to an uphill full step.
    def g(x: float) -> float:
        return x/math.sqrt(1+x*x)
    def h(x: float) -> float:
        return 1 / ((1+x*x)*math.sqrt(1+x*x))
    close(newton_step(2,g,h),-8)
    close(newton_step(2,g,h,0.25),-0.5)
    a=assessment()
    close(loss(0),0.0025)
    close(gradient(0),-0.1)
    close(hessian(0),2)
    close(newton_step(0,gradient,hessian),0.05)
    close(newton_step(0,gradient,hessian,0.5),0.025)
    assert a["newton_result"]["status"]=="gradient_tolerance"
    assert a["newton_result"]["iterations"]==1
    close(a["newton_result"]["x"],0.05)
    close(a["secant_curvature"],2)
    close(a["quasi_newton_update"],0.05)
    close(scalar_secant_curvature(-0.2,0.2,gradient),2)
    close(quasi_newton_step(0.1,gradient,2),0.05)
    rejects(TypeError,finite,True,"input")
    rejects(ValueError,newton_step,0,gradient,lambda x:-2)
    rejects(ValueError,newton_step,0,gradient,hessian,0)
    rejects(ValueError,scalar_secant_curvature,0,0,gradient)
    rejects(ValueError,scalar_secant_curvature,0,1,lambda x:-x)
    rejects(ValueError,quasi_newton_step,0,gradient,0)
    rejects(ValueError,newton_solve,0,gradient,hessian,max_iterations=0)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 16.6 independent reference checks")

if __name__=="__main__":
    run()
