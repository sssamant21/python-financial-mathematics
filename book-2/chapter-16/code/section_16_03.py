"""Book 02 Section 16.3: second-order classification."""
import json
import math
from fractions import Fraction

from collections.abc import Callable
from typing import TypedDict
import section_16_01 as pricing
from section_16_01 import finite as finite
from section_16_02 import saddle as saddle, separable

financial_loss = pricing.loss
financial_gradient = pricing.gradient
financial_hessian = pricing.hessian

def quadratic_minimum(x: float, y: float) -> float:
    return separable(x, y)

def quadratic_maximum(x: float, y: float) -> float:
    return -separable(x, y)

def _report(value: Fraction) -> float:
    try:
        return float(value)
    except OverflowError as exc:
        raise ValueError("result outside floating-point range") from exc

def quartic_minimum(x: float, y: float) -> float:
    return _report(Fraction(finite(x,"x"))**4 + Fraction(finite(y,"y"))**4)

def quartic_saddle(x: float, y: float) -> float:
    return _report(Fraction(finite(x,"x"))**4 - Fraction(finite(y,"y"))**4)

class Classification(TypedDict):
    eigenvalues: tuple[float, float]
    determinant: float
    category: str

def classify_hessian_2x2(a: float, b: float, c: float,
                         tolerance: float = 0.0) -> Classification:
    a,b,c=(finite(v,"Hessian entry") for v in (a,b,c))
    tol=finite(tolerance,"tolerance")
    if tol<0:
        raise ValueError("tolerance must be nonnegative")
    trace = Fraction(a) + Fraction(c)
    determinant = Fraction(a)*Fraction(c) - Fraction(b)**2
    if b==0:
        # The diagonal entries are the exact eigenvalues; avoid trace cancellation.
        eig1,eig2=max(a,c),min(a,c)
    elif max(abs(a),abs(b),abs(c)) < math.ldexp(1.,-1022):
        # Lift subnormals exactly before midpoint arithmetic, then round back.
        lifted=classify_hessian_2x2(*(math.ldexp(v,1022) for v in (a,b,c)))
        eig1,eig2=(math.ldexp(v,-1022) for v in lifted["eigenvalues"])
    elif a==c:
        eig1=finite(a+abs(b),"eigenvalue")
        eig2=finite(a-abs(b),"eigenvalue")
    else:
        # The large root adds like-signed terms. Recover the small root from
        # their product, using the exact determinant of the represented inputs.
        mid = a/2+c/2
        radius = math.hypot(a/2-c/2,b)
        large = finite(mid+math.copysign(radius,mid),"eigenvalue")
        small = float(determinant/Fraction(large))
        eig1,eig2=sorted((large,small),reverse=True)
    # Count eigenvalues above +tol and below -tol via the signs
    # of the determinant and trace of each shifted matrix.
    t = Fraction(tol)
    minus = determinant - t*trace + t*t
    plus = determinant + t*trace + t*t
    positive = minus < 0 or trace > 2*t
    negative = plus < 0 or trace < -2*t
    if minus > 0 and trace > 2*t:
        category = "positive definite"
    elif plus > 0 and trace < -2*t:
        category = "negative definite"
    elif positive and negative:
        category = "indefinite"
    elif positive:
        category = "positive semidefinite or numerically inconclusive"
    elif negative:
        category = "negative semidefinite or numerically inconclusive"
    else:
        category = "numerically inconclusive"
    return {"eigenvalues": (eig1, eig2), "determinant": _report(determinant),
            "category": category}

def centered_second_difference(fn: Callable[[float], float], x: float,
                               step: float = 1e-4) -> float:
    x=finite(x,"x")
    h=finite(step,"step")
    if h<=0:
        raise ValueError("step must be positive")
    xp,xm=finite(x+h,"x+step"),finite(x-h,"x-step")
    if not xm<x<xp:
        raise ValueError("step must change both represented inputs")
    denominator=finite(h*h,"finite-difference denominator")
    if denominator==0:
        raise ValueError("finite-difference denominator must be nonzero")
    fp,fm=finite(fn(xp),"callback at x+step"),finite(fn(xm),"callback at x-step")
    f0=finite(fn(x),"callback at x")
    return finite((fp-2*f0+fm)/denominator,"finite-difference estimate")

class Assessment(TypedDict):
    minimum: Classification
    maximum: Classification
    saddle: Classification
    zero_hessian: Classification
    positive_quadratic_at_stationary: float
    negative_quadratic_at_stationary: float
    quartic_minimum_at_origin: float
    quartic_saddle_at_origin: float
    financial_optimum: float
    financial_loss_at_optimum: float
    financial_gradient_at_optimum: float
    financial_hessian: float
    financial_hessian_finite_difference: float
    runtime_certified: bool
    independent_review_completed: bool

def assessment() -> Assessment:
    return {
        "minimum":classify_hessian_2x2(4,0,6),
        "maximum":classify_hessian_2x2(-4,0,-6),
        "saddle":classify_hessian_2x2(2,0,-2),
        "zero_hessian":classify_hessian_2x2(0,0,0),
        "positive_quadratic_at_stationary":quadratic_minimum(1,-2),
        "negative_quadratic_at_stationary":quadratic_maximum(1,-2),
        "quartic_minimum_at_origin":quartic_minimum(0,0),
        "quartic_saddle_at_origin":quartic_saddle(0,0),
        "financial_optimum":0.05,
        "financial_loss_at_optimum":financial_loss(0.05),
        "financial_gradient_at_optimum":financial_gradient(0.05),
        "financial_hessian":financial_hessian(),
        "financial_hessian_finite_difference":
            centered_second_difference(financial_loss,0.05),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
