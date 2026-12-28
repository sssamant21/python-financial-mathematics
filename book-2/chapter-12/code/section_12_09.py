"""Book 02 Section 12.9: educational exposure-matching solver capstone."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict

Rows = Sequence[Sequence[float]]
ExactRows = tuple[tuple[Fraction, ...], ...]


class Report(TypedDict):
    decision: str
    reason: str
    draft: bool
    factors: tuple[str, ...]
    instruments: tuple[str, ...]
    sensitivities: tuple[tuple[float, ...], ...]
    units: dict[str, str]
    positions: dict[str, float]
    target: dict[str, float]
    achieved: dict[str, float]
    residual_target_minus_actual: dict[str, float]
    factor_pass: dict[str, bool]
    factor_tolerances: dict[str, float]
    condition_pass: bool
    condition_number_inf: float
    condition_limit: float
    residual_inf: float
    normwise_backward_error_inf: float
    gross_position: float
    net_position: float
    pivot_tolerance: float
    runtime_certified: bool
    independent_review_completed: bool


class Assessment(TypedDict):
    reference: Report
    near_duplicate: Report


class NumericalFailure(ValueError):
    """The system cannot produce a report under the numerical policy."""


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


def _labels(items: Sequence[str]) -> tuple[str, ...]:
    _require_sequence(items)
    labels = tuple(items)
    if not labels or any(type(key) is not str or not key.strip() for key in labels):
        raise ValueError("labels must be nonempty strings")
    if len(set(labels)) != len(labels):
        raise ValueError("duplicate labels")
    return labels


@dataclass(frozen=True, init=False)
class Vector:
    labels: tuple[str, ...]
    values: tuple[float, ...]
    unit: str

    def __init__(self, labels: Sequence[str], values: Sequence[float], unit: str) -> None:
        keys = _labels(labels)
        _require_sequence(values)
        components = tuple(finite(v, "vector component") for v in values)
        if len(keys) != len(components):
            raise ValueError("vector shape mismatch")
        if type(unit) is not str or not unit.strip():
            raise ValueError("unit required")
        object.__setattr__(self, "labels", keys)
        object.__setattr__(self, "values", components)
        object.__setattr__(self, "unit", unit)

    def align(self, labels: Sequence[str]) -> "Vector":
        target = _labels(labels)
        if set(target) != set(self.labels):
            raise ValueError("vector labels mismatch")
        lookup = dict(zip(self.labels, self.values, strict=True))
        return Vector(target, tuple(lookup[k] for k in target), self.unit)


@dataclass(frozen=True, init=False)
class ExposureSystem:
    factors: tuple[str, ...]
    instruments: tuple[str, ...]
    rows: tuple[tuple[float, ...], ...]
    unit: str

    def __init__(self, factors: Sequence[str], instruments: Sequence[str],
                 rows: Sequence[Sequence[float]], unit: str) -> None:
        equations, unknowns = _labels(factors), _labels(instruments)
        _require_sequence(rows)
        data = []
        for row in rows:
            _require_sequence(row)
            data.append(tuple(finite(x, "matrix entry") for x in row))
        if len(data) != len(equations) or any(len(row) != len(unknowns) for row in data):
            raise ValueError("ragged or mismatched coefficient matrix")
        if type(unit) is not str or unit != "standardized_sensitivity":
            raise ValueError("matrix unit mismatch")
        object.__setattr__(self, "factors", equations)
        object.__setattr__(self, "instruments", unknowns)
        object.__setattr__(self, "rows", tuple(data))
        object.__setattr__(self, "unit", unit)


def _report(value: Fraction, name: str) -> float:
    try:
        result=float(value)
    except OverflowError as exc:
        raise NumericalFailure(f"{name} outside float range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise NumericalFailure(f"{name} not reportable")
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
        raise NumericalFailure("singular matrix")
    for k in range(n):
        pivot=max(range(k,n),key=lambda i:abs(a[i][k]))
        if a[pivot][k] == 0:
            raise NumericalFailure("singular matrix: zero pivot after row search")
        if abs(a[pivot][k]) <= tolerance*scale:
            raise NumericalFailure("nonzero pivot at or below threshold")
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

def gaussian_solve(rows: Rows, rhs: Sequence[float], relative_pivot_tolerance: float) -> tuple[float, ...]:
    _require_sequence(rhs)
    exact,tol=_rows_and_tolerance(rows,relative_pivot_tolerance)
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

def condition_inf(rows: Rows, tolerance: float) -> float:
    exact,tol=_rows_and_tolerance(rows,tolerance)
    return _report(_condition_exact(exact,tol),"condition number")

def evaluate(system: ExposureSystem, target: Vector, tolerances: Vector,
             condition_limit: float = 1000.0, pivot_tolerance: float = 1e-12) -> Report:
    if not isinstance(system,ExposureSystem) or not isinstance(target,Vector) or not isinstance(tolerances,Vector):
        raise TypeError("expected ExposureSystem and Vectors")
    if target.unit!="standardized_exposure" or tolerances.unit!="standardized_exposure":
        raise ValueError("target and tolerance unit mismatch")
    limit=finite(condition_limit,"condition limit")
    pivot=finite(pivot_tolerance,"pivot tolerance")
    if limit<1 or not 0<pivot<1:
        raise ValueError("invalid numerical guardrail")
    n=len(system.instruments)
    if n!=len(system.factors):
        raise ValueError("square matching system required")
    b=target.align(system.factors)
    allowed=tolerances.align(system.factors)
    if any(v<0 for v in allowed.values):
        raise ValueError("negative tolerance")
    x=gaussian_solve(system.rows,b.values,pivot)
    rows,tol=_rows_and_tolerance(system.rows,pivot)
    condition_exact=_condition_exact(rows,tol)
    condition=_report(condition_exact,"condition number")
    quantities=tuple(map(Fraction,x))
    targets=tuple(map(Fraction,b.values))
    achieved_exact=tuple(sum((a*v for a,v in zip(row,quantities,strict=True)),Fraction()) for row in rows)
    residual_exact=tuple(t-y for t,y in zip(targets,achieved_exact))
    achieved=tuple(_report(v,"achieved exposure") for v in achieved_exact)
    residual=tuple(_report(v,"residual") for v in residual_exact)
    factor_pass={label:abs(residual_exact[i])<=Fraction(allowed.values[i]) for i,label in enumerate(system.factors)}
    norm_a=max(sum(map(abs,row),Fraction()) for row in rows)
    norm_x=max(map(abs,quantities))
    norm_b=max(map(abs,targets))
    norm_r=max(map(abs,residual_exact))
    denominator=norm_a*norm_x+norm_b
    backward=_report(norm_r/denominator if denominator else Fraction(),"backward error")
    condition_pass=condition_exact<=Fraction(limit)
    accepted=all(factor_pass.values()) and condition_pass
    reason="accepted" if accepted else ("condition_guardrail_exceeded" if not condition_pass else "factor_tolerance_exceeded")
    return {"decision":"ACCEPT" if accepted else "REJECT","reason":reason,
            "draft":True, "condition_pass":condition_pass,
            "factors":system.factors, "instruments":system.instruments,
            "sensitivities":system.rows,
            "units":{"positions":"quantity","sensitivities":system.unit,
                     "exposures":b.unit,"tolerances":allowed.unit},
            "positions":dict(zip(system.instruments,x)),
            "target":dict(zip(system.factors,b.values)),
            "achieved":dict(zip(system.factors,achieved)),
            "residual_target_minus_actual":dict(zip(system.factors,residual)),
            "factor_pass":factor_pass,
            "factor_tolerances":dict(zip(system.factors,allowed.values)),
            "condition_number_inf":condition,"condition_limit":limit,
            "residual_inf":_report(norm_r,"residual norm"),"normwise_backward_error_inf":backward,
            "gross_position":_report(sum(map(abs,quantities),Fraction()),"gross position"),
            "net_position":_report(sum(quantities,Fraction()),"net position"),
            "pivot_tolerance":pivot,
            "runtime_certified":False,"independent_review_completed":False}

def assessment() -> Assessment:
    reference=ExposureSystem(("RATE","CREDIT"),("BOND_A","BOND_B"),((2,1),(1,-1)),"standardized_sensitivity")
    fragile=ExposureSystem(("RATE","CREDIT"),("HEDGE_A","HEDGE_B"),((1,1),(1,1.0001)),"standardized_sensitivity")
    return {"reference":evaluate(reference,Vector(("CREDIT","RATE"),(1,5),"standardized_exposure"),Vector(("CREDIT","RATE"),(0.10,0.15),"standardized_exposure")),
            "near_duplicate":evaluate(fragile,Vector(("RATE","CREDIT"),(2,2.0001),"standardized_exposure"),Vector(("RATE","CREDIT"),(0.01,0.01),"standardized_exposure"))}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
