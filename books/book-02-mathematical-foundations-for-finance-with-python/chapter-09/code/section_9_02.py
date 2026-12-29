"""Section 9.2: elasticity calculations and financial interpretation."""
import math
from collections.abc import Callable
from fractions import Fraction
from section_9_01 import demand_sensitivity as _reviewed_demand_sensitivity

def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside finite float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def _rational_report(exact: Fraction, zero: float = 0.0) -> float:
    if exact == 0:
        return zero
    try:
        result = float(exact)
    except OverflowError as exc:
        raise ValueError("elasticity outside finite float range") from exc
    if not math.isfinite(result):
        raise ValueError("elasticity outside finite float range")
    return result

def point_elasticity(x: float, value: float, derivative: float) -> float:
    x, y, d = finite(x, "x"), finite(value, "value"), finite(derivative, "derivative")
    if x == 0 or y == 0:
        raise ValueError("point elasticity requires nonzero input and output")
    exact = Fraction(x)*Fraction(d)/Fraction(y)
    zero = x*d/y if d == 0 else 0.0
    return _rational_report(exact, zero)

def arc_elasticity(x1: float, x2: float, y1: float, y2: float) -> float:
    x1, x2, y1, y2 = (finite(v,n) for v,n in
                       ((x1,"x1"),(x2,"x2"),(y1,"y1"),(y2,"y2")))
    a,b,c,d = map(Fraction,(x1,x2,y1,y2))
    if a == b or a+b == 0 or c+d == 0:
        raise ValueError("midpoint arc elasticity denominators must be nonzero")
    exact = (d-c)*(a+b)/((b-a)*(c+d))
    sign = 1 if (a+b)*(b-a)*(c+d)>0 else -1
    return _rational_report(exact, math.copysign(0.0,sign))

def constant_elasticity_demand(price: float, scale: float = 400, exponent: float = -1.5) -> dict[str, float]:
    p, a, e = finite(price,"price"), finite(scale,"scale"), finite(exponent,"exponent")
    if p <= 0 or a <= 0:
        raise ValueError("price and scale must be positive")
    result = _reviewed_demand_sensitivity(p,a,e)
    return {"quantity":result["quantity"], "derivative":result["absolute"],
            "elasticity":result["elasticity"]}

def linear_demand(price: float, intercept: float = 100, slope: float = 2) -> dict[str, float]:
    p, a, b = finite(price,"price"), finite(intercept,"intercept"), finite(slope,"slope")
    if p <= 0 or a <= 0 or b <= 0:
        raise ValueError("require positive price, intercept, slope, and quantity")
    P,A,B = map(Fraction,(p,a,b))
    q = A-B*P
    if q <= 0:
        raise ValueError("require positive price, intercept, slope, and quantity")
    # The model knows exact q>0 even if its float report underflows.
    return {"quantity":_rational_report(q), "derivative":-b,
            "elasticity":_rational_report(-B*P/q),
            "revenue":_rational_report(P*q),
            "revenue_derivative":_rational_report(A-2*B*P)}

def income_elasticity(income: float, scale: float = 5, exponent: float = 0.7) -> float:
    i, a, e = finite(income,"income"), finite(scale,"scale"), finite(exponent,"exponent")
    if i <= 0 or a <= 0:
        raise ValueError("income and scale must be positive")
    # Exact positive power model has I*Q'(I)/Q(I)=e;Q is not an output here.
    return e

def discounted_rate_elasticity(rate: float, years: float) -> float:
    r, t = finite(rate,"rate"), finite(years,"years")
    if r == 0 or t < 0:
        raise ValueError("rate must be nonzero and years nonnegative")
    if t == 0:
        return -r*t
    return _rational_report(-Fraction(r)*Fraction(t))

def centered_elasticity(function: Callable[[float], float], x: float, step: float = 1e-4) -> float:
    if not callable(function):
        raise TypeError("function must be callable")
    x, h = finite(x,"x"), finite(step,"step")
    plus, minus = x+h, x-h
    if (x == 0 or h <= 0 or not math.isfinite(plus) or
            not math.isfinite(minus) or plus == x or minus == x):
        raise ValueError("nonzero input and finite distinct perturbations required")
    value = finite(function(x),"f(x)")
    upper = finite(function(plus),"f(x+h)")
    lower = finite(function(minus),"f(x-h)")
    if value == 0:
        raise ValueError("point elasticity requires nonzero input and output")
    # Complete sampled nominal-2h ratio;do not round an intermediate derivative.
    exact = Fraction(x)*(Fraction(upper)-Fraction(lower))/(2*Fraction(h)*Fraction(value))
    return _rational_report(exact)

if __name__ == "__main__":
    print("Constant elasticity:",constant_elasticity_demand(20))
    print("Linear demand at 10:",linear_demand(10))
    print("Linear demand at 25:",linear_demand(25))
    print("Income elasticity:",income_elasticity(50000))
    print("Discounted rate elasticity:",discounted_rate_elasticity(0.04,5))
    print("Midpoint arc elasticity:",arc_elasticity(10,12,80,70))
