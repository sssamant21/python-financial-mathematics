"""Book 02 Section 16.6: Newton and scalar quasi-Newton methods."""
import json
from collections.abc import Callable
from typing import TypedDict
from section_16_01 import finite as finite
from section_16_05 import normalized_loss, normalized_gradient
from fractions import Fraction

Scalar = Callable[[float], float]

class Record(TypedDict):
    iteration: int
    x: float
    gradient: float

class Result(TypedDict):
    x: float
    iterations: int
    status: str
    history: list[Record]
    runtime_certified: bool

class Assessment(TypedDict):
    financial_optimum: float
    newton_result: Result
    secant_curvature: float
    quasi_newton_update: float
    loss_at_optimum: float
    runtime_certified: bool
    independent_review_completed: bool

def loss(rate: float) -> float:
    return normalized_loss(rate)

def gradient(rate: float) -> float:
    return normalized_gradient(rate)

def hessian(rate: float) -> float:
    finite(rate,"rate")
    return 2.0

def _curvature_update(x: float, g: float, curvature: float, damping: float) -> float:
    """Round the combined update once, avoiding intermediate range loss."""
    exact=Fraction(x)-Fraction(damping)*Fraction(g)/Fraction(curvature)
    try:
        result=float(exact)
    except OverflowError as exc:
        raise ValueError("curvature update outside floating-point range") from exc
    return finite(result,"curvature update")

def newton_step(x: float, grad: Scalar, hess: Scalar, damping: float = 1.0) -> float:
    x=finite(x,"x")
    g=finite(grad(x),"gradient")
    h=finite(hess(x),"hessian")
    alpha=finite(damping,"damping")
    if not 0<alpha<=1:
        raise ValueError("damping must lie in (0,1]")
    if h<=0:
        raise ValueError("positive curvature required for descent Newton step")
    return _curvature_update(x,g,h,alpha)

def newton_solve(x0: float, grad: Scalar, hess: Scalar, tolerance: float = 1e-12,
                 max_iterations: int = 30) -> Result:
    x=finite(x0,"initial point")
    tol=finite(tolerance,"tolerance")
    if tol<0 or type(max_iterations) is not int or not 1<=max_iterations<=10000:
        raise ValueError("invalid stopping controls")
    history: list[Record] = []
    status="max_iterations"
    for k in range(max_iterations+1):
        g=finite(grad(x),"gradient")
        history.append({"iteration":k,"x":x,"gradient":g})
        if abs(g)<=tol:
            status="gradient_tolerance"
            break
        if k==max_iterations:
            break
        curvature=finite(hess(x),"hessian")
        if curvature<=0:
            raise ValueError("positive curvature required for descent Newton step")
        trial=_curvature_update(x,g,curvature,1.0)
        if trial==x:
            status="stagnation"
            break
        x=trial
    return {"x":x,"iterations":len(history)-1,"status":status,
            "history":history,"runtime_certified":False}

def scalar_secant_curvature(x_old: float, x_new: float, grad: Scalar,
                            threshold: float = 1e-14) -> float:
    x_old=finite(x_old,"old point")
    x_new=finite(x_new,"new point")
    threshold=finite(threshold,"threshold")
    if threshold<0:
        raise ValueError("threshold must be nonnegative")
    s=Fraction(x_new)-Fraction(x_old)
    g_new=finite(grad(x_new),"gradient at new point")
    g_old=finite(grad(x_old),"gradient at old point")
    y=Fraction(g_new)-Fraction(g_old)
    # Compare the exact product of represented differences: avoid underflow,
    # overflow, or rounding across the user's strict absolute threshold.
    if s==0 or s*y<=Fraction(threshold):
        raise ValueError("nonpositive or insufficient curvature")
    try:
        curvature=float(y/s)
    except OverflowError as exc:
        raise ValueError("secant curvature outside floating-point range") from exc
    if curvature<=0:
        raise ValueError("positive secant curvature is outside floating-point range")
    return curvature

def quasi_newton_step(x: float, grad: Scalar, curvature: float) -> float:
    x=finite(x,"x")
    g=finite(grad(x),"gradient")
    b=finite(curvature,"curvature")
    if b<=0:
        raise ValueError("positive curvature required")
    return _curvature_update(x,g,b,1.0)

def assessment() -> Assessment:
    solved=newton_solve(0.0,gradient,hessian)
    curvature=scalar_secant_curvature(0.0,0.1,gradient)
    return {"financial_optimum":0.05,"newton_result":solved,
            "secant_curvature":curvature,
            "quasi_newton_update":quasi_newton_step(0,gradient,curvature),
            "loss_at_optimum":loss(0.05),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
