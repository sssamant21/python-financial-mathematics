"""Book 02 Section 12.10: cumulative matrix and finance assessment."""
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict

Rows = Sequence[Sequence[float]]
ExactRows = tuple[tuple[Fraction, ...], ...]


class Report(TypedDict):
    factors: tuple[str, ...]
    instruments: tuple[str, ...]
    sensitivities: Rows
    positions: dict[str, float]
    target: dict[str, float]
    achieved: dict[str, float]
    residual: dict[str, float]
    factor_tolerances: dict[str, float]
    factor_pass: dict[str, bool]
    condition_number_inf: float
    condition_limit: float
    condition_pass: bool
    decision: str
    reason: str
    runtime_certified: bool


class Assessment(TypedDict):
    reference: Report
    fragile: Report
    independent_review_completed: bool


def finite(x: float, name: str) -> float:
    if type(x) not in (int,float):
        raise TypeError(f"{name} must be numeric (bool excluded)")
    try:
        value=float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value

def _require_sequence(items: object) -> None:
    if not isinstance(items, Sequence) or isinstance(items, (str, bytes, bytearray, memoryview)):
        raise TypeError("supply an ordered sequence such as a list or tuple")


def checked_labels(labels: Sequence[str], name: str) -> tuple[str, ...]:
    _require_sequence(labels)
    keys = tuple(labels)
    if not keys or any(type(x) is not str or not x.strip() for x in keys):
        raise ValueError(f"{name}: nonempty labels required")
    if len(set(keys)) != len(keys):
        raise ValueError(f"{name}: duplicate labels")
    return keys


def align(labels: Sequence[str], values: Sequence[float], order: Sequence[str]) -> tuple[float, ...]:
    _require_sequence(values)
    source = checked_labels(labels, "source labels")
    target = checked_labels(order, "target labels")
    numbers = tuple(finite(v, "vector component") for v in values)
    if len(source) != len(numbers) or set(source) != set(target):
        raise ValueError("label or shape mismatch")
    mapping = dict(zip(source, numbers, strict=True))
    return tuple(mapping[x] for x in target)


def matrix_checked(rows: Rows, n: int) -> tuple[tuple[float, ...], ...]:
    _require_sequence(rows)
    data = []
    for row in rows:
        _require_sequence(row)
        data.append(tuple(finite(x, "matrix entry") for x in row))
    if n < 1 or len(data) != n or any(len(row) != n for row in data):
        raise ValueError("nonempty square matrix required")
    return tuple(data)


def _report(value: Fraction, name: str) -> float:
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise ValueError(f"{name} not reportable")
    return result

def _rows_and_tolerance(rows: Rows, tolerance: float) -> tuple[ExactRows, Fraction]:
    _require_sequence(rows)
    for row in rows:
        _require_sequence(row)
    n=len(rows)
    if n==0 or any(len(row)!=n for row in rows):
        raise ValueError("square system required")
    tol=Fraction(finite(tolerance,"pivot tolerance"))
    if not 0<tol<1:
        raise ValueError("invalid pivot tolerance")
    return tuple(tuple(Fraction(finite(v,"coefficient")) for v in row) for row in rows),tol

def _solve_exact(rows: ExactRows, rhs: tuple[Fraction, ...], tolerance: Fraction) -> tuple[Fraction, ...]:
    n=len(rows)
    if len(rhs)!=n:
        raise ValueError("square system required")
    a=[list(row) for row in rows]
    b=list(rhs)
    scale=max(abs(v) for row in a for v in row)
    if scale==0:
        raise ValueError("singular matrix")
    for k in range(n):
        pivot=max(range(k,n),key=lambda i:abs(a[i][k]))
        if a[pivot][k] == 0:
            raise ValueError("singular matrix: zero pivot after row search")
        if abs(a[pivot][k]) <= tolerance*scale:
            raise ValueError("nonzero pivot at or below threshold")
        if pivot!=k:
            a[k],a[pivot]=a[pivot],a[k]
            b[k],b[pivot]=b[pivot],b[k]
        for i in range(k+1,n):
            factor=a[i][k]/a[k][k]
            a[i][k]=Fraction(0)
            for j in range(k+1,n):
                a[i][j]-=factor*a[k][j]
            b[i]-=factor*b[k]
    x=[Fraction(0)]*n
    for i in range(n-1,-1,-1):
        tail=sum(a[i][j]*x[j] for j in range(i+1,n))
        x[i]=(b[i]-tail)/a[i][i]
    return tuple(x)

def gaussian_solve(rows: Rows, rhs: Sequence[float], relative_tolerance: float = 1e-12) -> tuple[float, ...]:
    _require_sequence(rhs)
    exact,tol=_rows_and_tolerance(rows,relative_tolerance)
    target=tuple(Fraction(finite(v,"target")) for v in rhs)
    return tuple(_report(v,"solution") for v in _solve_exact(exact,target,tol))

def _condition_exact(rows: ExactRows, tolerance: Fraction) -> Fraction:
    n=len(rows)
    norm_a=max(sum(map(abs,row), Fraction()) for row in rows)
    inverse_columns=[]
    for j in range(n):
        basis=tuple(Fraction(i==j) for i in range(n))
        inverse_columns.append(_solve_exact(rows,basis,tolerance))
    norm_inv=max(sum((abs(inverse_columns[j][i]) for j in range(n)), Fraction()) for i in range(n))
    return norm_a*norm_inv

def condition_inf(rows: Rows, tolerance: float = 1e-12) -> float:
    exact,tol=_rows_and_tolerance(rows,tolerance)
    return _report(_condition_exact(exact,tol),"condition number")

def assess(rows: Rows, factors: Sequence[str], instruments: Sequence[str],
           target_labels: Sequence[str], target_values: Sequence[float],
           tolerance_labels: Sequence[str], tolerance_values: Sequence[float],
           condition_limit: float = 1000.0) -> Report:
    factors=checked_labels(factors,"factor labels")
    instruments=checked_labels(instruments,"instrument labels")
    if len(factors)!=len(instruments):
        raise ValueError("square exposure system required")
    a=matrix_checked(rows,len(factors))
    b=align(target_labels,target_values,factors)
    limits=align(tolerance_labels,tolerance_values,factors)
    if any(v<0 for v in limits):
        raise ValueError("negative tolerance")
    guardrail=finite(condition_limit,"condition guardrail")
    if guardrail<1:
        raise ValueError("condition guardrail must be at least one")
    x=gaussian_solve(a,b)
    exact,tol=_rows_and_tolerance(a,1e-12)
    quantities=tuple(map(Fraction,x))
    targets=tuple(map(Fraction,b))
    achieved_exact=tuple(sum((c*v for c,v in zip(row,quantities,strict=True)),Fraction()) for row in exact)
    residual_exact=tuple(t-y for t,y in zip(targets,achieved_exact))
    achieved=tuple(_report(v,"achieved") for v in achieved_exact)
    residual=tuple(_report(v,"residual") for v in residual_exact)
    passed={factor:abs(residual_exact[i])<=Fraction(limits[i]) for i,factor in enumerate(factors)}
    kappa_exact=_condition_exact(exact,tol)
    kappa=_report(kappa_exact,"condition number")
    condition_pass=kappa_exact<=Fraction(guardrail)
    accepted=all(passed.values()) and condition_pass
    return {"factors":tuple(factors),"instruments":tuple(instruments),"sensitivities":a,
            "target":dict(zip(factors,b)),"factor_tolerances":dict(zip(factors,limits)),
            "condition_limit":guardrail,"condition_pass":condition_pass,
            "positions":dict(zip(instruments,x)),"achieved":dict(zip(factors,achieved)),
            "residual":dict(zip(factors,residual)),"factor_pass":passed,
            "condition_number_inf":kappa,
            "decision":"ACCEPT" if accepted else "REJECT",
            "reason":"accepted" if accepted else ("condition_guardrail_exceeded" if not condition_pass else "factor_tolerance_exceeded"),
            "runtime_certified":False}

def assessment() -> Assessment:
    a=((2,1),(1,-1))
    reference=assess(a,("RATE","CREDIT"),("BOND_A","BOND_B"),
                     ("CREDIT","RATE"),(1,5),("CREDIT","RATE"),(0.10,0.15))
    fragile=assess(((1,1),(1,1.0001)),("RATE","CREDIT"),("HEDGE_A","HEDGE_B"),
                   ("RATE","CREDIT"),(2,2.0001),("RATE","CREDIT"),(0.01,0.01))
    return {"reference":reference,"fragile":fragile,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
