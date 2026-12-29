"""Section 12.8: financial residuals and factor-specific acceptance."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict


class Evaluation(TypedDict):
    factors: tuple[str, ...]
    instruments: tuple[str, ...]
    sensitivities: tuple[tuple[float, ...], ...]
    units: dict[str, str]
    positions: dict[str, float]
    target: dict[str, float]
    achieved: dict[str, float]
    residual_target_minus_actual: dict[str, float]
    absolute_residual: dict[str, float]
    tolerances: dict[str, float]
    factor_pass: dict[str, bool]
    accepted: bool
    residual_inf: float
    relative_target_residual_inf: float | None
    normwise_backward_error_inf: float | None
    runtime_certified: bool


class Assessment(TypedDict):
    exact: Evaluation
    imperfect: Evaluation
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
class ExposureMatrix:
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


def evaluate(matrix: ExposureMatrix, positions: Vector, target: Vector, tolerances: Vector) -> Evaluation:
    if not isinstance(matrix,ExposureMatrix) or not all(isinstance(v,Vector) for v in (positions,target,tolerances)):
        raise TypeError("expected ExposureMatrix and Vector operands")
    if (positions.unit,target.unit,tolerances.unit)!=("quantity","standardized_exposure","standardized_exposure"):
        raise ValueError("unit mismatch")
    p=positions.align(matrix.instruments)
    b=target.align(matrix.factors)
    limits=tolerances.align(matrix.factors)
    if any(value<0 for value in limits.values):
        raise ValueError("tolerances must be nonnegative")
    rows=tuple(tuple(Fraction(v) for v in row) for row in matrix.rows)
    quantities=tuple(map(Fraction,p.values))
    targets=tuple(map(Fraction,b.values))
    achieved_exact=tuple(sum((a*x for a,x in zip(row,quantities)), Fraction()) for row in rows)
    residual_exact=tuple(t-y for t,y in zip(targets,achieved_exact))
    def report(value: Fraction, name: str) -> float:
        try:
            result=finite(float(value),name)
        except OverflowError as exc:
            raise ValueError(f"{name} outside float range") from exc
        if value and result==0:
            raise ValueError(f"{name} not reportable")
        return result
    achieved=tuple(report(v,"achieved exposure") for v in achieved_exact)
    residual=tuple(report(v,"residual") for v in residual_exact)
    abs_residual=tuple(abs(v) for v in residual_exact)
    residual_inf=max(abs_residual)
    target_inf=max(map(abs,targets))
    matrix_inf=max(sum(map(abs,row),Fraction()) for row in rows)
    positions_inf=max(map(abs,quantities))
    denominator=matrix_inf*positions_inf+target_inf
    relative_target=residual_inf/target_inf if target_inf else (Fraction() if residual_inf==0 else None)
    backward=residual_inf/denominator if denominator else (Fraction() if residual_inf==0 else None)
    passed={label:abs_residual[i]<=Fraction(limits.values[i]) for i,label in enumerate(matrix.factors)}
    return {"factors":matrix.factors, "instruments":matrix.instruments,
            "sensitivities":matrix.rows,
            "units":{"positions":p.unit,"sensitivities":matrix.unit,"exposures":b.unit,
                     "tolerances":limits.unit},
            "absolute_residual":dict(zip(matrix.factors, map(abs,residual))),
            "positions":dict(zip(matrix.instruments,p.values)),
            "target":dict(zip(matrix.factors,b.values)),
            "achieved":dict(zip(matrix.factors,achieved)),
            "residual_target_minus_actual":dict(zip(matrix.factors,residual)),
            "tolerances":dict(zip(matrix.factors,limits.values)),
            "factor_pass":passed,"accepted":all(passed.values()),
            "residual_inf":report(residual_inf,"residual norm"),
            "relative_target_residual_inf":report(relative_target,"relative residual") if relative_target is not None else None,
            "normwise_backward_error_inf":report(backward,"backward error") if backward is not None else None,
            "runtime_certified":False}

def assessment() -> Assessment:
    a=ExposureMatrix(("RATE","CREDIT"),("BOND_A","BOND_B"),((2,1),(1,-1)),"standardized_sensitivity")
    b=Vector(("CREDIT","RATE"),(1,5),"standardized_exposure")
    limits=Vector(("CREDIT","RATE"),(0.10,0.15),"standardized_exposure")
    return {"exact":evaluate(a,Vector(("BOND_A","BOND_B"),(2,1),"quantity"),b,limits),
            "imperfect":evaluate(a,Vector(("BOND_B","BOND_A"),(1.1,1.9),"quantity"),b,limits),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
