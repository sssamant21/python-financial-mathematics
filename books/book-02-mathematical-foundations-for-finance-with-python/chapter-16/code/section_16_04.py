"""Book 02 Section 16.4: convex sets and convex objectives."""
import json
from fractions import Fraction

from collections.abc import Callable
from typing import TypedDict
from section_16_01 import finite as finite
from section_16_03 import centered_second_difference as centered_second_difference

Matrix = tuple[tuple[float, float], tuple[float, float]]

def _report(value: Fraction) -> float:
    try:
        return float(value)
    except OverflowError as exc:
        raise ValueError("polynomial result outside floating-point range") from exc

def convex_combination(x: float, y: float, weight: float) -> float:
    x,y,weight=(finite(v,"combination input") for v in (x,y,weight))
    if not 0<=weight<=1:
        raise ValueError("weight must be between zero and one")
    w=Fraction(weight)
    return float(w*Fraction(x)+(1-w)*Fraction(y))

def quadratic(x: float) -> float:
    x=finite(x,"x")
    return finite(x*x,"quadratic")

def quartic(x: float) -> float:
    x=finite(x,"x")
    return _report(Fraction(x)**4)

def nonconvex(x: float) -> float:
    x=finite(x,"x")
    return _report(Fraction(x)**2 - Fraction(x)**4)

def convexity_gap(fn: Callable[[float], float], x: float, y: float, weight: float) -> float:
    midpoint=convex_combination(x,y,weight)
    x,y,weight=(finite(v,"convexity input") for v in (x,y,weight))
    if fn is quadratic or fn is quartic or fn is nonconvex:
        # Var(Z) is the quadratic gap. Split the quartic gap into
        # Var(Z²) + Var(Z) * (E[Z²] + E[Z]²) before rounding.
        w, a, b = Fraction(weight), Fraction(x), Fraction(y)
        gap2 = w*(1-w)*(a-b)**2
        if fn is quadratic:
            return _report(gap2)
        mean = w*a + (1-w)*b
        second = w*a*a + (1-w)*b*b
        gap4 = gap2*((a+b)**2 + second + mean**2)
        return _report(gap4 if fn is quartic else gap2-gap4)
    fx,fy,fm=(finite(fn(point),"objective value") for point in (x,y,midpoint))
    # Combine the reported samples exactly; midpoint and callback rounding remain.
    w=Fraction(weight)
    try:
        return float(w*Fraction(fx)+(1-w)*Fraction(fy)-Fraction(fm))
    except OverflowError as exc:
        raise ValueError("convexity gap outside floating-point range") from exc

def portfolio_variance(w1: float, w2: float) -> float:
    w1,w2=finite(w1,"w1"),finite(w2,"w2")
    x,y=Fraction(w1),Fraction(w2)
    try:
        return float((4*x*x+2*x*y+9*y*y)/100)
    except OverflowError as exc:
        raise ValueError("variance outside floating-point range") from exc

def portfolio_gradient(w1: float, w2: float) -> tuple[float, float]:
    w1,w2=finite(w1,"w1"),finite(w2,"w2")
    x,y=Fraction(w1),Fraction(w2)
    return float((4*x+y)/50),float((x+9*y)/50)

def portfolio_hessian() -> Matrix:
    return ((0.08,0.02),(0.02,0.18))

def covariance_determinant() -> float:
    return 35 / 10000

def weighted_linear_loss(theta1: float, theta2: float) -> float:
    theta1,theta2=finite(theta1,"theta1"),finite(theta2,"theta2")
    a,b=Fraction(theta1)-2,Fraction(theta2)+1
    try:
        return float(a*a/2+b*b)
    except OverflowError as exc:
        raise ValueError("weighted loss outside floating-point range") from exc

def weighted_linear_hessian() -> Matrix:
    return ((1.0,0.0),(0.0,2.0))

class Assessment(TypedDict):
    convex_combination: float
    quadratic_gap: float
    quartic_second_derivative_at_zero: float
    nonconvex_second_derivative_at_one: float
    budget_weights: tuple[float, float]
    budget_minimum_variance: float
    portfolio_variance: float
    portfolio_gradient: tuple[float, float]
    portfolio_hessian: Matrix
    covariance_determinant: float
    weighted_linear_minimum: float
    weighted_linear_hessian: Matrix
    quadratic_second_derivative_numeric: float
    runtime_certified: bool
    independent_review_completed: bool

def assessment() -> Assessment:
    return {
        "convex_combination":convex_combination(0,2,0.25),
        "quadratic_gap":convexity_gap(quadratic,-1,3,0.5),
        "quartic_second_derivative_at_zero":0.0,
        "nonconvex_second_derivative_at_one":-10.0,
        "budget_weights": (8/11, 3/11),
        "budget_minimum_variance": portfolio_variance(8/11, 3/11),
        "portfolio_variance":portfolio_variance(0.6,0.4),
        "portfolio_gradient":portfolio_gradient(0.6,0.4),
        "portfolio_hessian":portfolio_hessian(),
        "covariance_determinant":covariance_determinant(),
        "weighted_linear_minimum":weighted_linear_loss(2,-1),
        "weighted_linear_hessian":weighted_linear_hessian(),
        "quadratic_second_derivative_numeric":centered_second_difference(quadratic,1),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
