"""Book 02 Section 13.6: educational Householder QR least-squares solver."""
import json
from collections.abc import Sequence
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from typing import TypedDict

from section_13_02 import (
    Rows, checked_labels, finite as finite, matrix_checked, pivot_basis,
)

labels = checked_labels


class Report(TypedDict):
    dimensions: tuple[int, int]
    unit: str
    relative_tolerance: float
    column_scales: dict[str, float]
    target: dict[str, float]
    positions: dict[str, float]
    achieved: dict[str, float]
    residual_target_minus_achieved: dict[str, float]
    objective_half_squared_l2: float
    gradient: dict[str, float]
    gradient_underflow: list[str]
    scaled_stationarity: float
    solver: str
    runtime_certified: bool


class Assessment(TypedDict):
    reference: Report
    independent_review_completed: bool


def rounded(value: Fraction, name: str) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if value and not result and name != "gradient":
        raise ValueError(f"nonzero {name} rounds to zero")
    return result


def _householder(a: Rows, b: Sequence[float], scales: Sequence[float],
                 tol: float) -> list[float]:
    """Triangularize the augmented array, then undo column scaling."""
    m, n = len(a), len(scales)
    work = [[Decimal(x)/Decimal(d) for x,d in zip(row,scales,strict=True)]
            + [Decimal(y)] for row,y in zip(a,b,strict=True)]
    for k in range(n):
        v = [row[k] for row in work[k:]]
        norm = sum((x*x for x in v), Decimal(0)).sqrt()
        if norm <= Decimal(tol):
            raise ValueError("small pivot after column scaling")
        v[0] += norm if v[0] >= 0 else -norm
        vv = sum((x*x for x in v), Decimal(0))
        for j in range(k,n+1):
            dot = sum((x*work[i][j] for i,x in enumerate(v,k)), Decimal(0))
            multiplier = 2*dot/vv
            for i,x in enumerate(v,k):
                work[i][j] -= multiplier*x
    y = [Decimal(0)]*n
    for i in reversed(range(n)):
        rhs = work[i][n] - sum((work[i][j]*y[j] for j in range(i+1,n)), Decimal(0))
        y[i] = rhs/work[i][i]
    return [rounded(Fraction(x)/Fraction(d),"position") for x,d in zip(y,scales,strict=True)]


def solve_qr(factors: Sequence[str], instruments: Sequence[str], rows: Rows,
             target_labels: Sequence[str], target_values: Sequence[float],
             relative_tolerance: float = 1e-12, *,
             unit: str = "standardized_exposure") -> Report:
    keys = labels(factors, "factors")
    names = labels(instruments, "instruments")
    m, n = len(keys), len(names)
    if m < n:
        raise ValueError("full-column-rank solver requires rows >= columns")
    if unit != "standardized_exposure":
        raise ValueError("standardized exposures required")
    a = matrix_checked(rows, keys, names)
    source = labels(target_labels, "target labels", m)
    if set(source) != set(keys):
        raise ValueError("target labels mismatch")
    values = matrix_checked((target_values,), ("target",), source)[0]
    target = dict(zip(source,values))
    b = [target[key] for key in keys]
    tol = finite(relative_tolerance, "relative tolerance")
    if pivot_basis(a,keys,names,tol)["rank"] < n:
        raise ValueError("dependent columns in represented input")
    scales = [max(abs(row[j]) for row in a) for j in range(n)]
    with localcontext(Context(prec=80)):
        positions = _householder(a,b,scales,tol)

    # Evaluate the returned binary64 positions in the original factor units.
    q = list(map(Fraction,positions))
    achieved = [sum((Fraction(x)*y for x,y in zip(row,q)), Fraction()) for row in a]
    residual = [Fraction(x)-y for x,y in zip(b,achieved)]
    loss = sum((z*z for z in residual), Fraction())/2
    gradient = [-sum((Fraction(row[j])*z for row,z in zip(a,residual)), Fraction())
                for j in range(n)]
    size = max(map(abs,map(Fraction,b))) + max(map(abs,achieved))
    stationarity = max(abs(g)/Fraction(d) for g,d in zip(gradient,scales))
    return {
        "dimensions": (m,n), "unit": unit, "relative_tolerance": tol,
        "column_scales": dict(zip(names,scales)), "target": target,
        "positions": dict(zip(names,positions)),
        "achieved": {k:rounded(x,"exposure") for k,x in zip(keys,achieved)},
        "residual_target_minus_achieved": {k:rounded(z,"residual") for k,z in zip(keys,residual)},
        "objective_half_squared_l2": rounded(loss,"objective"),
        "gradient": {k:rounded(g,"gradient") for k,g in zip(names,gradient)},
        "gradient_underflow": [k for k,g in zip(names,gradient) if g and float(g) == 0],
        "scaled_stationarity": float(stationarity/size) if size else 0.0,
        "solver": "educational_householder_qr", "runtime_certified": False,
    }


def assessment() -> Assessment:
    result=solve_qr(("RATE","CREDIT","LIQUIDITY"),("BOND_A","BOND_B"),
                    ((1,0),(0,1),(1,1)),
                    ("LIQUIDITY","RATE","CREDIT"),(6,2,3))
    return {"reference":result,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
