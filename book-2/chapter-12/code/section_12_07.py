"""Book 02 Section 12.7: condition numbers and financial perturbations."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict

Pair = tuple[float, float]
Rows = tuple[Pair, Pair]
Labels = tuple[str, str]


ExactRows = tuple[tuple[Fraction, ...], ...]


class Solution(TypedDict):
    positions: dict[str, float]
    residual: dict[str, float]
    gross: float
    net: float


class Study(TypedDict):
    condition_number_inf: float
    before: Solution
    after: Solution
    relative_target_change_inf: float
    relative_position_change_inf: float
    worst_case_bound: float
    bound_satisfied: bool
    high_sensitivity_warning: bool
    runtime_certified: bool


class Assessment(TypedDict):
    well_conditioned: Study
    nearly_dependent: Study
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


def labels_checked(values: Sequence[str], name: str) -> Labels:
    _require_sequence(values)
    labels = tuple(values)
    if len(labels) != 2 or any(type(x) is not str or not x.strip() for x in labels):
        raise ValueError(f"{name}: exactly two nonempty labels required")
    if labels[0] == labels[1]:
        raise ValueError(f"{name}: duplicate labels")
    return labels[0], labels[1]


def _pair(values: Sequence[float]) -> Pair:
    _require_sequence(values)
    items = tuple(values)
    if len(items) != 2:
        raise ValueError("expected two entries")
    return finite(items[0], "entry"), finite(items[1], "entry")


@dataclass(frozen=True, init=False)
class Matrix2:
    row_labels: Labels
    column_labels: Labels
    rows: Rows
    unit: str

    def __init__(self, row_labels: Sequence[str], column_labels: Sequence[str],
                 rows: Sequence[Sequence[float]], unit: str) -> None:
        _require_sequence(rows)
        data = tuple(_pair(row) for row in rows)
        if len(data) != 2:
            raise ValueError("matrix must be 2x2")
        if type(unit) is not str or unit != "standardized_sensitivity":
            raise ValueError("expected standardized_sensitivity")
        object.__setattr__(self, "row_labels", labels_checked(row_labels, "row labels"))
        object.__setattr__(self, "column_labels", labels_checked(column_labels, "column labels"))
        object.__setattr__(self, "rows", data)
        object.__setattr__(self, "unit", unit)


@dataclass(frozen=True, init=False)
class Vector2:
    labels: Labels
    values: Pair
    unit: str

    def __init__(self, labels: Sequence[str], values: Sequence[float], unit: str) -> None:
        if type(unit) is not str or unit != "standardized_exposure":
            raise ValueError("expected standardized_exposure")
        object.__setattr__(self, "labels", labels_checked(labels, "vector labels"))
        object.__setattr__(self, "values", _pair(values))
        object.__setattr__(self, "unit", unit)

    def align(self, labels: Sequence[str]) -> "Vector2":
        target = labels_checked(labels, "target labels")
        if set(target) != set(self.labels):
            raise ValueError("target labels mismatch")
        lookup = dict(zip(self.labels, self.values, strict=True))
        return Vector2(target, tuple(lookup[x] for x in target), self.unit)


def _report(value: Fraction, name: str) -> float:
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise ValueError(f"{name} outside reportable float range")
    return result


def _parts(a: Matrix2) -> tuple[ExactRows, Fraction]:
    if not isinstance(a,Matrix2):
        raise TypeError("expected Matrix2")
    rows=tuple(tuple(Fraction(x) for x in row) for row in a.rows)
    (u,v),(w,z)=rows
    scale=max(abs(u),abs(v),abs(w),abs(z))
    det=u*z-v*w
    if det == 0:
        raise ValueError("singular matrix")
    if abs(det) <= Fraction(1e-15)*scale*scale:
        raise ValueError("nonzero determinant at or below the relative threshold")
    return rows,det

def _inverse_exact(rows: ExactRows, det: Fraction) -> ExactRows:
    (u,v),(w,z)=rows
    return ((z/det,-v/det),(-w/det,u/det))

def _norm(rows: ExactRows) -> Fraction:
    return max(sum(map(abs,row), Fraction()) for row in rows)

def inverse_rows(a: Matrix2) -> tuple[tuple[float, ...], ...]:
    rows,det=_parts(a)
    return tuple(tuple(_report(x,"inverse") for x in row)
                 for row in _inverse_exact(rows,det))

def infinity_norm(rows: Sequence[Sequence[float]]) -> float:
    _require_sequence(rows)
    data = []
    for row in rows:
        _require_sequence(row)
        data.append(tuple(Fraction(finite(x, "coefficient")) for x in row))
    if not data or not data[0] or any(len(row) != len(data[0]) for row in data):
        raise ValueError("expected a nonempty rectangular matrix")
    return _report(_norm(tuple(data)), "infinity norm")


def condition_inf(a: Matrix2) -> float:
    rows,det=_parts(a)
    return _report(_norm(rows)*_norm(_inverse_exact(rows,det)),"condition number")

def solve(a: Matrix2, b: Vector2) -> Solution:
    if not isinstance(a,Matrix2) or not isinstance(b,Vector2):
        raise TypeError("expected Matrix2 and Vector2")
    target=b.align(a.row_labels)
    rows,det=_parts(a)
    (u,v),(w,z)=rows
    t1,t2=map(Fraction,target.values)
    x=tuple(_report(value,"solution") for value in
            ((z*t1-v*t2)/det,(u*t2-w*t1)/det))
    reported=tuple(map(Fraction,x))
    residual=tuple(_report(t-sum((c*p for c,p in zip(row,reported)), Fraction()),"residual")
                   for t,row in zip((t1,t2),rows))
    return {"positions":dict(zip(a.column_labels,x)),
            "residual":dict(zip(a.row_labels,residual)),
            "gross":_report(sum(map(abs,reported), Fraction()),"gross"),
            "net":_report(sum(reported, Fraction()),"net")}

def perturbation_study(a: Matrix2, b: Vector2, delta: Vector2) -> Study:
    if not isinstance(a,Matrix2) or not isinstance(b,Vector2) or not isinstance(delta,Vector2):
        raise TypeError("expected Matrix2 and Vector2 targets")
    base=b.align(a.row_labels)
    change=delta.align(a.row_labels)
    original=tuple(map(Fraction,base.values))
    shifted=Vector2(base.labels,tuple(_report(v+Fraction(d),"shifted target")
                     for v,d in zip(original,change.values)),"standardized_exposure")
    effective=tuple(map(Fraction,shifted.values))
    before=solve(a,base)
    after=solve(a,shifted)
    rows,det=_parts(a)
    inv=_inverse_exact(rows,det)
    def exact_positions(target: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
        return tuple(sum((c*t for c,t in zip(row,target)), Fraction()) for row in inv)
    x=exact_positions(original)
    y=exact_positions(effective)
    def norm(values: tuple[Fraction, ...]) -> Fraction:
        return max(map(abs,values))
    norm_b=norm(original)
    norm_x=norm(x)
    if norm_b==0 or norm_x==0:
        raise ValueError("relative perturbation requires nonzero target and solution")
    observed_exact=norm(tuple(v-u for u,v in zip(x,y)))/norm_x
    input_exact=norm(tuple(v-u for u,v in zip(original,effective)))/norm_b
    kappa_exact=_norm(rows)*_norm(inv)
    bound_exact=kappa_exact*input_exact
    observed=_report(observed_exact,"observed relative change")
    input_change=_report(input_exact,"relative target change")
    kappa=_report(kappa_exact,"condition number")
    bound=_report(bound_exact,"condition bound")
    return {"condition_number_inf":kappa,"before":before,"after":after,
            "relative_target_change_inf":input_change,
            "relative_position_change_inf":observed,
            "worst_case_bound":bound,
            "bound_satisfied":observed_exact<=bound_exact,
            "high_sensitivity_warning":kappa_exact>=1000,
            "runtime_certified":False}

def assessment() -> Assessment:
    stable=Matrix2(("RATE","CREDIT"),("BOND_A","BOND_B"),((2,1),(1,-1)),"standardized_sensitivity")
    fragile=Matrix2(("RATE","CREDIT"),("HEDGE_A","HEDGE_B"),((1,1),(1,1.0001)),"standardized_sensitivity")
    return {"well_conditioned":perturbation_study(stable,Vector2(("CREDIT","RATE"),(1,5),"standardized_exposure"),Vector2(("RATE","CREDIT"),(0,0.03),"standardized_exposure")),
            "nearly_dependent":perturbation_study(fragile,Vector2(("RATE","CREDIT"),(2,2.0001),"standardized_exposure"),Vector2(("CREDIT","RATE"),(0.001,0),"standardized_exposure")),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
