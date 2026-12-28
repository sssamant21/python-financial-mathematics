"""Section 11.3: label-safe inner products and financial valuation."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict


class Assessment(TypedDict):
    portfolio_value_USD: float
    signed_short_portfolio_value_USD: float
    gross_short_portfolio_notional_USD: float
    weighted_simple_return: float
    linear_factor_pnl_USD: float
    runtime_certified: bool
    independent_review_completed: bool


def finite(x: float, name: str) -> float:
    if type(x) not in (int,float):
        raise TypeError(f"{name} must be numeric (bool excluded)")
    try:
        v=float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} out of range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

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


def _require_vectors(left: object, right: object) -> None:
    if not isinstance(left, Vector) or not isinstance(right, Vector):
        raise TypeError("expected Vector operands")


def dot(left: Vector, right: Vector) -> float:
    _require_vectors(left, right)
    if left.axis!=right.axis:
        raise ValueError("axis mismatch")
    aligned=right.align(left.labels)
    exact=sum(Fraction(x)*Fraction(y) for x,y in zip(left.values,aligned.values))
    try:
        value=float(exact)
    except OverflowError as exc:
        raise ValueError("dot product outside float range") from exc
    if exact and value==0:
        raise ValueError("dot product outside reportable float range")
    return finite(value,"dot product")

def market_value(prices: Vector, holdings: Vector) -> float:
    _require_vectors(prices, holdings)
    if prices.unit!="USD/share" or holdings.unit!="shares" or prices.axis!="asset" or holdings.axis!="asset":
        raise ValueError("expected asset prices USD/share and holdings shares")
    return dot(prices,holdings)

def gross_notional(prices: Vector, holdings: Vector) -> float:
    _require_vectors(prices, holdings)
    if prices.unit!="USD/share" or holdings.unit!="shares" or prices.axis!="asset" or holdings.axis!="asset":
        raise ValueError("expected asset prices USD/share and holdings shares")
    aligned=holdings.align(prices.labels)
    exact=sum(abs(Fraction(p)*Fraction(q)) for p,q in zip(prices.values,aligned.values))
    try:
        value=float(exact)
    except OverflowError as exc:
        raise ValueError("gross outside float range") from exc
    if exact and value==0:
        raise ValueError("gross outside reportable float range")
    return finite(value,"gross")

def weighted_return(weights: Vector, returns: Vector) -> float:
    _require_vectors(weights, returns)
    if weights.unit!="weight" or returns.unit!="simple_return" or weights.axis!="asset" or returns.axis!="asset":
        raise ValueError("expected asset weights and simple returns")
    total = sum((Fraction(w) for w in weights.values), Fraction(0))
    if abs(total-1)>Fraction(1e-10)*max(abs(total),Fraction(1)):
        raise ValueError("weights must sum to one")
    return dot(weights,returns)

def factor_pnl(sensitivities: Vector, shocks: Vector) -> float:
    _require_vectors(sensitivities, shocks)
    if sensitivities.unit!="USD/factor_unit" or shocks.unit!="factor_unit" or sensitivities.axis!="factor" or shocks.axis!="factor":
        raise ValueError("expected factor sensitivities and shocks")
    return dot(sensitivities,shocks)

def assessment() -> Assessment:
    labels=("ALPHA","BETA","GAMMA")
    prices=Vector(labels,(100,50,25),"USD/share")
    holdings=Vector(("GAMMA","ALPHA","BETA"),(10,2,4),"shares")
    short=Vector(labels,(2,-4,10),"shares")
    weights=Vector(labels,(0.5,0.3,0.2),"weight")
    returns=Vector(("GAMMA","ALPHA","BETA"),(0.04,0.02,-0.01),"simple_return")
    sensitivities=Vector(("FACTOR_A","FACTOR_B"),(10000,-5000),"USD/factor_unit","factor")
    shocks=Vector(("FACTOR_B","FACTOR_A"),(-0.02,0.01),"factor_unit","factor")
    return {"portfolio_value_USD":market_value(prices,holdings),
            "signed_short_portfolio_value_USD":market_value(prices,short),
            "gross_short_portfolio_notional_USD":gross_notional(prices,short),
            "weighted_simple_return":weighted_return(weights,returns),
            "linear_factor_pnl_USD":factor_pnl(sensitivities,shocks),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
