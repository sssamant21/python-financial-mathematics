"""Book 02 Section 15.4: gradients and directional derivatives."""
import json
import math
from fractions import Fraction
from typing import TypedDict

Pair = tuple[float, float]
Matrix = tuple[Pair, Pair]
Triple = tuple[float, float, float]

def number(value: object, name: str) -> float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{name} must be a real number, excluding bool")
    try:
        v=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

def pair(values: object, name: str) -> Pair:
    if not isinstance(values,(tuple,list)) or len(values)!=2:
        raise ValueError(f"{name} must have two components")
    return (number(values[0],name),number(values[1],name))

def covariance(matrix: object) -> Matrix:
    if not isinstance(matrix,(tuple,list)) or len(matrix)!=2:
        raise ValueError("covariance must be 2x2")
    a=pair(matrix[0],"covariance row")
    b=pair(matrix[1],"covariance row")
    if not math.isclose(a[1],b[0],rel_tol=1e-12,abs_tol=1e-14):
        raise ValueError("covariance must be symmetric")
    off=float((Fraction(a[1])+Fraction(b[0]))/2)
    determinant=number(a[0]*b[1]-off*off,"covariance determinant")
    if a[0]<=0 or determinant<=0:
        raise ValueError("covariance must be positive definite")
    return ((a[0],off),(off,b[1]))

def _rounded(value: Fraction) -> float:
    try:
        return float(value)
    except OverflowError as exc:
        raise ValueError("portfolio result outside floating-point range") from exc


def _product(matrix: object, weights: object) -> tuple[Fraction, Fraction]:
    # Round only at the output. Near a hedge, large terms can nearly cancel.
    (a, b), (_, c) = covariance(matrix)
    x, y = map(Fraction, pair(weights, "weights"))
    return Fraction(a)*x + Fraction(b)*y, Fraction(b)*x + Fraction(c)*y


def portfolio_variance(matrix: object, weights: object) -> float:
    x, y = pair(weights, "weights")
    first, second = _product(matrix, (x, y))
    return _rounded(Fraction(x)*first + Fraction(y)*second)


def portfolio_gradient(matrix: object, weights: object) -> Pair:
    first, second = _product(matrix, weights)
    return _rounded(2*first), _rounded(2*second)


def unit_direction(direction: object) -> Pair:
    x, y = pair(direction, "direction")
    scale = max(abs(x), abs(y))
    if scale == 0:
        raise ValueError("direction must be nonzero")
    x, y = x/scale, y/scale
    norm = math.hypot(x, y)
    return x/norm, y/norm


def directional_derivative(matrix: object, weights: object, direction: object) -> float:
    first, second = _product(matrix, weights)
    x, y = unit_direction(direction)
    return _rounded(2*(first*Fraction(x) + second*Fraction(y)))


def valuation_gradient(principal: float, rate: float, years: float) -> Triple:
    p=number(principal,"principal")
    r=number(rate,"rate")
    t=number(years,"years")
    if p<0 or t<0:
        raise ValueError("principal and years must be nonnegative")
    try:
        if r*t < -3000:
            return (0.,0.,-0.)
        if r*t < 0 or (0 < r*t < 710 and min(p*t,p*r) < 2.0**-1022):
            from decimal import Context, Decimal, localcontext
            with localcontext(Context(prec=80)):
                factor=(Decimal(r)*Decimal(t)).exp()
                value=Decimal(p)*factor
                return (number(float(factor), "principal partial"),
                        number(float(value*Decimal(t)), "rate partial"),
                        number(float(value*Decimal(r)), "time partial"))
        exp=math.exp(r*t)
    except OverflowError as exc:
        raise ValueError("valuation overflow") from exc
    return (number(exp, "principal partial"), number(p*t*exp, "rate partial"),
            number(p*r*exp, "time partial"))


class Assessment(TypedDict):
    portfolio_variance: float
    portfolio_gradient: Pair
    unit_weight_preserving_direction: Pair
    directional_derivative: float
    quadratic_curvature_coefficient: float
    finite_step: float
    exact_variance_change: float
    linear_variance_change: float
    valuation_gradient: Triple
    valuation_path_derivative: float
    runtime_certified: bool
    independent_review_completed: bool


def assessment() -> Assessment:
    c=((0.04,0.01),(0.01,0.09))
    w=(0.6,0.4)
    u=unit_direction((1,-1))
    h=0.01
    base=portfolio_variance(c,w)
    shocked=portfolio_variance(c,(w[0]+h*u[0],w[1]+h*u[1]))
    gradient=portfolio_gradient(c,w)
    valuation=valuation_gradient(1000,0.05,2)
    return {
        "portfolio_variance":base,
        "portfolio_gradient":gradient,
        "unit_weight_preserving_direction":u,
        "directional_derivative":directional_derivative(c,w,(1,-1)),
        "quadratic_curvature_coefficient":portfolio_variance(c,u),
        "finite_step":h,
        "exact_variance_change":shocked-base,
        "linear_variance_change":h*directional_derivative(c,w,(1,-1)),
        "valuation_gradient":valuation,
        "valuation_path_derivative":
            math.fsum((valuation[0]*100,valuation[1]*0.01,valuation[2]*0.5)),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
