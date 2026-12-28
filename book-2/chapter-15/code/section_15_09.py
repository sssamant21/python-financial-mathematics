"""Book 02 Section 15.9: multi-input valuation sensitivity engine."""
import json
import math
from collections.abc import Sequence
from decimal import Context, Decimal, localcontext
from fractions import Fraction as Q
from typing import TypedDict

Pair = tuple[float, float]
Triple = tuple[float, float, float]
Matrix = tuple[Triple, Triple, Triple]
Row = tuple[Q, Q, Q]
Block = tuple[Row, Row, Row]
Model = tuple[Q, Row, Block]


class Scenario(TypedDict):
    base_inputs: Triple
    shock: Triple
    shocked_inputs: Triple
    base_values: Pair
    shocked_values: Pair
    jacobian: tuple[Triple, Triple]
    hessians: tuple[Matrix, Matrix]
    exact_changes: Pair
    first_order_changes: Pair
    second_order_changes: Pair
    first_order_errors: Pair
    second_order_errors: Pair
    absolute_first_order_errors: Pair
    absolute_second_order_errors: Pair
    portfolio_base: float
    portfolio_shocked: float
    portfolio_exact_change: float
    portfolio_first_order_change: float
    portfolio_second_order_change: float
    portfolio_first_order_error: float
    portfolio_second_order_error: float
    absolute_portfolio_first_order_error: float
    absolute_portfolio_second_order_error: float


class Assessment(Scenario):
    finite_difference_columns: tuple[Pair, Pair, Pair]
    runtime_certified: bool
    independent_review_completed: bool


def real(value: object, label: str) -> float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{label} must be numeric, excluding bool")
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{label} outside floating-point range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{label} must be finite")
    return result

def triple(values: object, label: str) -> Triple:
    if not isinstance(values,(list,tuple)) or len(values)!=3:
        raise ValueError(f"{label} must contain three values")
    return real(values[0],label), real(values[1],label), real(values[2],label)

def valid_inputs(values: object) -> Triple:
    p,r,t=triple(values,"inputs")
    if p<=0 or t<0:
        raise ValueError("principal must be positive and years nonnegative")
    return p,r,t

def _float(x: Q) -> float:
    try:
        return float(x)
    except OverflowError as exc:
        raise ValueError("result outside floating-point range") from exc


def _factor(z: Q, sign: int) -> Q:
    if abs(z) > 1500:
        raise ValueError("one of the two valuations overflows")
    with localcontext(Context(prec=100)):
        exponent = Decimal(z.numerator)/Decimal(z.denominator)
        return Q((sign*exponent).exp()) / (1 if sign == 1 else 2)


def valuation(principal: float, rate: float, years: float) -> Pair:
    p, r, t = valid_inputs((principal, rate, years))
    z = Q(r)*Q(t)
    return _float(Q(p)*_factor(z, 1)), _float(Q(p)*_factor(z, -1))


def _model(base: Triple, sign: int) -> Model:
    p, r, t = map(Q, base)
    a = _factor(r*t, sign)
    v = p*a
    cross = (sign+r*t)*v
    gradient = (a, sign*t*v, sign*r*v)
    hessian = ((Q(0), sign*t*a, sign*r*a),
               (sign*t*a, t*t*v, cross),
               (sign*r*a, cross, r*r*v))
    return v, gradient, hessian


def _row(row: Row) -> Triple:
    return _float(row[0]), _float(row[1]), _float(row[2])


def _matrix(block: Block) -> Matrix:
    return _row(block[0]), _row(block[1]), _row(block[2])


def jacobian(principal: float, rate: float, years: float) -> tuple[Triple, Triple]:
    base = valid_inputs((principal, rate, years))
    return _row(_model(base, 1)[1]), _row(_model(base, -1)[1])


def hessians(principal: float, rate: float, years: float) -> tuple[Matrix, Matrix]:
    base = valid_inputs((principal, rate, years))
    return _matrix(_model(base, 1)[2]), _matrix(_model(base, -1)[2])


def _dot(a: Sequence[Q], b: Sequence[Q]) -> Q:
    if len(a) != len(b):
        raise ValueError("vector dimensions differ")
    return sum((x*y for x, y in zip(a,b)), Q(0))


def dot(a: Sequence[float], b: Sequence[float]) -> float:
    return _float(_dot([Q(real(x,"dot input")) for x in a],
                       [Q(real(y,"dot input")) for y in b]))


def _quadratic(matrix: Sequence[Sequence[Q]], vector: Sequence[Q]) -> Q:
    return _dot(vector, [_dot(row, vector) for row in matrix])


def quadratic_form(matrix: Sequence[Sequence[float]], vector: Sequence[float]) -> float:
    rows = [[Q(real(x,"matrix entry")) for x in row] for row in matrix]
    return _float(_quadratic(rows, [Q(real(x,"vector entry")) for x in vector]))


def _change(base: Triple, shock: Row, sign: int) -> Q:
    p, r, t = map(Q, base)
    dp, dr, dt = shock
    z = r*t
    shift = sign*(t*dr+r*dt+dr*dt)
    if abs(shift) <= Q(1,100):
        # Retain shocks smaller than one ulp of either displayed level.
        term = growth = shift
        for k in range(2,25):
            term = term*shift/k
            growth += term
        return _factor(z,sign)*(dp+(p+dp)*growth)
    return (p+dp)*_factor(z+sign*shift,sign)-p*_factor(z,sign)


def scenario(base: object, shock: object) -> Scenario:
    point = valid_inputs(base)
    move = triple(shock, "shock")
    p, r, t = point
    dp, dr, dt = move
    new = valid_inputs((p+dp,r+dr,t+dt))
    h = Q(dp), Q(dr), Q(dt)
    models = _model(point,1), _model(point,-1)
    levels = [model[0] for model in models]
    exact = [_change(point,h,s) for s in (1,-1)]
    shocked = [levels[i]+exact[i] for i in range(2)]
    first = [_dot(model[1],h) for model in models]
    second = [first[i]+_quadratic(models[i][2],h)/2 for i in range(2)]
    err1 = [first[i]-exact[i] for i in range(2)]
    err2 = [second[i]-exact[i] for i in range(2)]

    def pair(x: Sequence[Q]) -> Pair:
        return _float(x[0]), _float(x[1])

    def total(x: Sequence[Q]) -> float:
        return _float(x[0]+x[1])

    return {
        "base_inputs":point, "shock":move, "shocked_inputs":new,
        "base_values":pair(levels), "shocked_values":pair(shocked),
        "jacobian":(_row(models[0][1]), _row(models[1][1])),
        "hessians":(_matrix(models[0][2]), _matrix(models[1][2])),
        "exact_changes":pair(exact), "first_order_changes":pair(first),
        "second_order_changes":pair(second),
        "first_order_errors":pair(err1), "second_order_errors":pair(err2),
        "absolute_first_order_errors":pair(list(map(abs,err1))),
        "absolute_second_order_errors":pair(list(map(abs,err2))),
        "portfolio_base":total(levels), "portfolio_shocked":total(shocked),
        "portfolio_exact_change":total(exact),
        "portfolio_first_order_change":total(first),
        "portfolio_second_order_change":total(second),
        "portfolio_first_order_error":total(err1),
        "portfolio_second_order_error":total(err2),
        "absolute_portfolio_first_order_error":abs(total(err1)),
        "absolute_portfolio_second_order_error":abs(total(err2)),
    }


def centered_jacobian_column(base: object, index: int, step: float) -> Pair:
    x=list(valid_inputs(base))
    if type(index) is not int or index not in (0,1,2):
        raise ValueError("index must be 0, 1, or 2")
    h=real(step,"finite-difference step")
    if h<=0:
        raise ValueError("step must be positive")
    center=x[index]
    if not math.isfinite(center+h) or not math.isfinite(center-h) or center+h==center or center-h==center:
        raise ValueError("step must produce finite distinct perturbations")
    # Use the actual spacing of the two rounded evaluation points.
    spacing=(center+h)-(center-h)
    if not math.isfinite(spacing):
        raise OverflowError("finite-difference denominator exceeds float range")
    plus=x.copy()
    minus=x.copy()
    plus[index]+=h
    minus[index]-=h
    vp=valuation(*plus)
    vm=valuation(*minus)
    return (real((vp[0]-vm[0])/spacing,"finite difference"),
            real((vp[1]-vm[1])/spacing,"finite difference"))


def assessment() -> Assessment:
    base=(1000,0.05,2)
    return {**scenario(base,(100,0.01,0.5)),
            "finite_difference_columns":(
                centered_jacobian_column(base,0,0.01),
                centered_jacobian_column(base,1,1e-5),
                centered_jacobian_column(base,2,1e-4)),
            "runtime_certified":False, "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
