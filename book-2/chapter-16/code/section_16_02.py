"""Book 02 Section 16.2: stationary points and first-order conditions."""
import json
import math
from fractions import Fraction

from collections.abc import Callable
from typing import TypedDict
import section_16_01 as pricing
from section_16_01 import finite as finite

financial_loss = pricing.loss
financial_gradient = pricing.gradient
financial_optimum = pricing.analytic_minimizer

def scalar_quadratic(x: float) -> float:
    x=finite(x,"x")
    return finite((x-3)*(x-3)+5,"scalar objective")

def scalar_gradient(x: float) -> float:
    return finite(2*(finite(x,"x")-3),"scalar gradient")

def cubic(x: float) -> float:
    x=finite(x,"x")
    return finite(x*x*x,"cubic")

def saddle(x: float, y: float) -> float:
    x,y=finite(x,"x"),finite(y,"y")
    try:
        return float(Fraction(x)**2-Fraction(y)**2)
    except OverflowError as exc:
        raise ValueError("saddle outside floating-point range") from exc

def separable(x: float, y: float) -> float:
    x,y=finite(x,"x"),finite(y,"y")
    return finite(2*((x-1)*(x-1))+3*((y+2)*(y+2)),"separable objective")

def separable_gradient(x: float, y: float) -> tuple[float, float]:
    x,y=finite(x,"x"),finite(y,"y")
    return (finite(4*(x-1),"gradient x"),finite(6*(y+2),"gradient y"))

def coupled_loss(x: float, y: float) -> float:
    x,y=finite(x,"x"),finite(y,"y")
    # The two squared residuals reduce to twice the squared distance to (2,1).
    dx,dy=Fraction(x)-2,Fraction(y)-1
    try:
        return float(2*(dx*dx+dy*dy))
    except OverflowError as exc:
        raise ValueError("coupled loss outside floating-point range") from exc

def coupled_gradient(x: float, y: float) -> tuple[float, float]:
    x,y=finite(x,"x"),finite(y,"y")
    return (finite(4*x-8,"gradient x"),finite(4*y-4,"gradient y"))

def centered_difference(fn: Callable[[float], float], x: float, step: float = 1e-5) -> float:
    x=finite(x,"x")
    h=finite(step,"step")
    if h<=0:
        raise ValueError("step must be positive")
    xp,xm=finite(x+h,"x+step"),finite(x-h,"x-step")
    if not xm<x<xp:
        raise ValueError("step must change both represented inputs")
    denominator=finite(2*h,"finite-difference denominator")
    if denominator==0:
        raise ValueError("finite-difference denominator must be nonzero")
    fp,fm=finite(fn(xp),"callback at x+step"),finite(fn(xm),"callback at x-step")
    return finite((fp-fm)/denominator,"finite-difference estimate")

class Assessment(TypedDict):
    scalar_stationary_point: float
    scalar_minimum_value: float
    scalar_gradient_at_optimum: float
    cubic_stationary_point: float
    cubic_values_near_zero: tuple[float, float]
    saddle_axis_values: tuple[float, float]
    separable_stationary_point: tuple[float, float]
    separable_gradient_at_optimum: tuple[float, float]
    coupled_stationary_point: tuple[float, float]
    coupled_loss_at_optimum: float
    coupled_gradient_at_optimum: tuple[float, float]
    financial_optimal_rate: float
    financial_loss_at_optimum: float
    financial_gradient_at_optimum: float
    financial_gradient_finite_difference: float
    runtime_certified: bool
    independent_review_completed: bool

def assessment() -> Assessment:
    optimum=financial_optimum()
    return {
        "scalar_stationary_point":3.0,
        "scalar_minimum_value":scalar_quadratic(3),
        "scalar_gradient_at_optimum":scalar_gradient(3),
        "cubic_stationary_point":0.0,
        "cubic_values_near_zero":(cubic(-0.1),cubic(0.1)),
        "saddle_axis_values":(saddle(1,0),saddle(0,1)),
        "separable_stationary_point":(1.0,-2.0),
        "separable_gradient_at_optimum":separable_gradient(1,-2),
        "coupled_stationary_point":(2.0,1.0),
        "coupled_loss_at_optimum":coupled_loss(2,1),
        "coupled_gradient_at_optimum":coupled_gradient(2,1),
        "financial_optimal_rate":optimum,
        "financial_loss_at_optimum":financial_loss(optimum),
        "financial_gradient_at_optimum":financial_gradient(optimum),
        "financial_gradient_finite_difference":centered_difference(financial_loss,0.04),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
