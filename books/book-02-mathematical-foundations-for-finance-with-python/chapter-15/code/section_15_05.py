"""Book 02 Section 15.5: Jacobians of vector-valued functions."""
import json
import math
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from typing import TypedDict

Pair = tuple[float, float]
Matrix = tuple[Pair, Pair]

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

def algebra_outputs(x: float, y: float) -> Pair:
    x=number(x,"x")
    y=number(y,"y")
    return number(x*x+y,"algebra output"), number(x*y*y,"algebra output")

def algebra_jacobian(x: float, y: float) -> Matrix:
    x=number(x,"x")
    y=number(y,"y")
    return ((number(2*x,"jacobian"),1.0),
            (number(y*y,"jacobian"),number(2*x*y,"jacobian")))

def _growth(rate: float, years: float) -> tuple[Decimal, Decimal]:
    if years < 0:
        raise ValueError("years must be nonnegative")
    z = Decimal(rate)*Decimal(years)
    if z > 355:
        raise ValueError("second financial output exceeds float range")
    # Even the largest rate or horizon cannot rescue a partial below this cutoff.
    if z < -1500:
        return Decimal(0), Decimal(0)
    return z.exp(), (2*z).exp()


def financial_outputs(rate: float, years: float) -> Pair:
    r, t = number(rate,"rate"), number(years,"years")
    with localcontext(Context(prec=80)):
        first, second = _growth(r, t)
        return (number(float(1000*first), "first output"),
                number(float(500*second), "second output"))


def financial_jacobian(rate: float, years: float) -> Matrix:
    r, t = number(rate,"rate"), number(years,"years")
    with localcontext(Context(prec=80)):
        first, second = _growth(r, t)
        # Round each partial only after multiplying by the input exposure.
        def row(factor: Decimal) -> Pair:
            return (number(float(1000*factor*Decimal(t)), "rate partial"),
                    number(float(1000*factor*Decimal(r)), "time partial"))
        return row(first), row(second)


def apply_jacobian(jacobian: object, displacement: object) -> Pair:
    if not isinstance(jacobian,(tuple,list)) or len(jacobian)!=2:
        raise ValueError("jacobian must be 2x2")
    if not isinstance(displacement,(tuple,list)) or len(displacement)!=2:
        raise ValueError("displacement must have two components")
    dx=(number(displacement[0],"displacement"),
        number(displacement[1],"displacement"))
    output=[]
    for row in jacobian:
        if not isinstance(row,(tuple,list)) or len(row)!=2:
            raise ValueError("jacobian must be 2x2")
        dot = sum(Fraction(number(row[i], "jacobian entry"))*Fraction(dx[i])
                  for i in range(2))
        try:
            output.append(float(dot))
        except OverflowError as exc:
            raise ValueError("jacobian product exceeds float range") from exc
    return output[0], output[1]


def centered_financial_column(rate: float, years: float, column: int, step: float = 1e-5) -> Pair:
    r=number(rate,"rate")
    t=number(years,"years")
    h=number(step,"step")
    if h<=0:
        raise ValueError("step must be positive")
    if type(column) is not int or column not in (0,1):
        raise ValueError("column must be 0 or 1")
    center=r if column==0 else t
    if not math.isfinite(center+h) or not math.isfinite(center-h) or center+h==center or center-h==center:
        raise ValueError("step must produce finite distinct perturbations")
    span = (center+h) - (center-h)
    if not math.isfinite(span):
        raise OverflowError("finite-difference denominator exceeds float range")
    if column==0:
        plus=financial_outputs(r+h,t)
        minus=financial_outputs(r-h,t)
    else:
        if t-h<0:
            raise ValueError("centered time perturbation leaves domain")
        plus=financial_outputs(r,t+h)
        minus=financial_outputs(r,t-h)
    # Both outputs are strictly monotone unless the held input is zero.
    if (t if column == 0 else r) != 0 and any(x == y for x, y in zip(plus, minus)):
        raise ValueError("indistinguishable endpoint values; try a larger step")
    return (number((plus[0]-minus[0])/span, "finite difference"),
            number((plus[1]-minus[1])/span, "finite difference"))


class Assessment(TypedDict):
    algebra_outputs: Pair
    algebra_jacobian: Matrix
    algebra_first_order_change: Pair
    algebra_exact_change: Pair
    financial_outputs: Pair
    financial_jacobian: Matrix
    financial_first_order_change: Pair
    financial_exact_change: Pair
    centered_rate_column: Pair
    centered_time_column: Pair
    jacobian_determinant: float
    runtime_certified: bool
    independent_review_completed: bool


def assessment() -> Assessment:
    r,t=0.05,2.0
    shock=(0.01,0.5)
    base=financial_outputs(r,t)
    shocked=financial_outputs(r+shock[0],t+shock[1])
    j=financial_jacobian(r,t)
    before, after = algebra_outputs(2,3), algebra_outputs(2.1,2.8)
    return {
        "algebra_outputs":algebra_outputs(2,3),
        "algebra_jacobian":algebra_jacobian(2,3),
        "algebra_first_order_change":
            apply_jacobian(algebra_jacobian(2,3),(0.1,-0.2)),
        "algebra_exact_change":
            (after[0]-before[0], after[1]-before[1]),
        "financial_outputs":base,
        "financial_jacobian":j,
        "financial_first_order_change":apply_jacobian(j,shock),
        "financial_exact_change":(shocked[0]-base[0], shocked[1]-base[1]),
        "centered_rate_column":centered_financial_column(r,t,0),
        "centered_time_column":centered_financial_column(r,t,1),
        "jacobian_determinant":number(j[0][0]*j[1][1]-j[0][1]*j[1][0],
                                      "jacobian determinant"),
        "runtime_certified":False,
        "independent_review_completed":False,
    }

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
