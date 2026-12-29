"""Section 11.7: label-safe portfolio weights and exposure constraints."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict


class ConstraintReport(TypedDict):
    feasible: bool
    breaches: list[str]
    exposures: dict[str, float]


class Assessment(TypedDict):
    position_values_USD: dict[str, float]
    long_only_weights: dict[str, float]
    long_only_policy: ConstraintReport
    long_short_values_USD: dict[str, float]
    long_short_weights: dict[str, float]
    long_short_exposures: dict[str, float]
    long_short_policy: ConstraintReport
    runtime_certified: bool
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
    axis: str

    def __init__(self, labels: Sequence[str], values: Sequence[float],
                 unit: str, axis: str = "asset") -> None:
        keys = _labels(labels)
        _require_sequence(values)
        components = tuple(values)
        if len(keys) != len(components):
            raise ValueError("labels and values must have equal lengths")
        if type(unit) is not str or not unit.strip():
            raise ValueError("unit must be nonempty")
        if type(axis) is not str or not axis.strip():
            raise ValueError("axis must be nonempty")
        object.__setattr__(self, "labels", keys)
        object.__setattr__(self, "values", tuple(finite(v, "component") for v in components))
        object.__setattr__(self, "unit", unit)
        object.__setattr__(self, "axis", axis)

    def align(self, labels: Sequence[str]) -> "Vector":
        target = _labels(labels)
        if set(target) != set(self.labels):
            raise ValueError("missing or unexpected labels")
        mapping = dict(zip(self.labels, self.values, strict=True))
        return Vector(target, tuple(mapping[k] for k in target), self.unit, self.axis)


def _report(x: Fraction, name: str) -> float:
    try:
        value=float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(value) or (x and value==0):
        raise ValueError(f"{name} outside reportable float range")
    return value

def weights_from_values(values: Vector, nav: float) -> Vector:
    if not isinstance(values,Vector) or values.unit!="USD" or values.axis!="asset":
        raise ValueError("expected USD position values")
    nav=finite(nav,"NAV")
    if nav<=0:
        raise ValueError("NAV must be positive")
    return Vector(values.labels,tuple(_report(Fraction(v)/Fraction(nav),"weight") for v in values.values),"weight")

def values_from_holdings(prices: Vector, holdings: Vector) -> Vector:
    if not isinstance(prices,Vector) or not isinstance(holdings,Vector):
        raise TypeError("expected vectors")
    if prices.axis != "asset" or holdings.axis != "asset":
        raise ValueError("expected asset axis")
    if prices.unit!="USD/share" or holdings.unit!="shares":
        raise ValueError("expected USD/share and shares")
    aligned=holdings.align(prices.labels)
    return Vector(prices.labels,tuple(_report(Fraction(p)*Fraction(q),"position value") for p,q in zip(prices.values,aligned.values)),"USD")

def _exposures(weights: Vector) -> dict[str, Fraction]:
    if not isinstance(weights,Vector) or weights.unit!="weight" or weights.axis!="asset":
        raise ValueError("expected weights")
    w=tuple(map(Fraction,weights.values))
    long = sum((x for x in w if x > 0), Fraction(0))
    short = sum((-x for x in w if x < 0), Fraction(0))
    return {"net":long-short,"long":long,"short":short,"gross":long+short}

def exposures(weights: Vector) -> dict[str, float]:
    return {k:_report(v,k) for k,v in _exposures(weights).items()}

def check_constraints(
    weights: Vector, budget: float = 1.0, long_only: bool = False,
    absolute_cap: float | None = None, gross_cap: float | None = None,
    tolerance: float = 1e-10,
) -> ConstraintReport:
    if not isinstance(weights,Vector) or weights.unit!="weight" or weights.axis!="asset":
        raise ValueError("expected weights")
    budget=finite(budget,"budget")
    tolerance=finite(tolerance,"tolerance")
    if tolerance<0 or tolerance>1e-6:
        raise ValueError("tolerance outside allowed range")
    if type(long_only) is not bool:
        raise TypeError("long_only must be bool")
    if absolute_cap is not None:
        absolute_cap=finite(absolute_cap,"absolute cap")
        if absolute_cap<0:
            raise ValueError("absolute cap must be nonnegative")
    if gross_cap is not None:
        gross_cap=finite(gross_cap,"gross cap")
        if gross_cap<0:
            raise ValueError("gross cap must be nonnegative")
    exact_exp=_exposures(weights)
    exp={k:_report(v,k) for k,v in exact_exp.items()}
    target, allowance = Fraction(budget), Fraction(tolerance)
    breaches=[]
    if abs(exact_exp["net"]-target)>allowance:
        breaches.append("budget")
    if long_only:
        breaches.extend(f"long_only:{label}" for label,w in zip(weights.labels,weights.values) if Fraction(w)< -allowance)
    if absolute_cap is not None:
        breaches.extend(f"absolute_cap:{label}" for label,w in zip(weights.labels,weights.values) if abs(Fraction(w))>Fraction(absolute_cap)+allowance)
    if gross_cap is not None and exact_exp["gross"]>Fraction(gross_cap)+allowance:
        breaches.append("gross_cap")
    return {"feasible":not breaches,"breaches":breaches,"exposures":exp}

def assessment() -> Assessment:
    prices=Vector(("ALPHA","BETA","GAMMA"),(100,50,25),"USD/share")
    holdings=Vector(("GAMMA","ALPHA","BETA"),(800,500,600),"shares")
    values=values_from_holdings(prices,holdings)
    weights=weights_from_values(values,100000)
    long_only=check_constraints(weights,long_only=True,absolute_cap=0.6,gross_cap=1.0)
    short_holdings = Vector(("BETA", "GAMMA", "ALPHA"), (-800, 800, 1200), "shares")
    short_values = values_from_holdings(prices, short_holdings)
    short_weights = weights_from_values(short_values, 100000)
    short_report=check_constraints(short_weights,long_only=True,absolute_cap=0.6,gross_cap=1.5)
    return {"position_values_USD":dict(zip(values.labels,values.values)),
            "long_only_weights":dict(zip(weights.labels,weights.values)),
            "long_only_policy":long_only,
            "long_short_values_USD": dict(zip(short_values.labels, short_values.values)),
            "long_short_weights": dict(zip(short_weights.labels, short_weights.values)),
            "long_short_exposures":exposures(short_weights),
            "long_short_policy":short_report,
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
