"""Book 02 Section 11.1: immutable, label-safe financial vectors."""
from collections.abc import Sequence
from dataclasses import dataclass
from typing import TypedDict
import json
import math


class Assessment(TypedDict):
    quantity_metadata: dict[str, str]
    price_labels: tuple[str, ...]
    holdings_source_labels: tuple[str, ...]
    aligned_holdings: tuple[float, ...]
    position_values: dict[str, float]
    portfolio_total_USD: float
    invalid_positional_total_USD: float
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
class LabeledVector:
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

    def align(self, labels: Sequence[str]) -> "LabeledVector":
        target = _labels(labels)
        if set(target) != set(self.labels):
            raise ValueError("missing or unexpected labels")
        mapping = dict(zip(self.labels, self.values, strict=True))
        return LabeledVector(target, tuple(mapping[k] for k in target), self.unit, self.axis)


def market_values(prices: LabeledVector, holdings: LabeledVector) -> LabeledVector:
    if not isinstance(prices, LabeledVector) or not isinstance(holdings, LabeledVector):
        raise TypeError("expected labeled vectors")
    if prices.axis != "asset" or holdings.axis != "asset":
        raise ValueError("asset axis required")
    if prices.unit != "USD/share" or holdings.unit != "shares":
        raise ValueError("expected USD/share prices and shares holdings")
    aligned = holdings.align(prices.labels)
    values = []
    for price, quantity in zip(prices.values, aligned.values, strict=True):
        product = finite(price * quantity, "position value")
        if product == 0 and price != 0 and quantity != 0:
            raise ValueError("nonzero position value rounded to zero")
        values.append(product)
    return LabeledVector(prices.labels, values, "USD", "asset")


def assessment() -> Assessment:
    prices=LabeledVector(("ALPHA","BETA","GAMMA"),(100,50,25),"USD/share")
    holdings=LabeledVector(("GAMMA","ALPHA","BETA"),(10,2,4),"shares")
    positions=market_values(prices,holdings)
    incorrect=math.fsum(p*q for p,q in zip(prices.values,holdings.values))
    return {"quantity_metadata":{"axis":"asset","prices":"USD/share",
                                 "holdings":"shares","positions":"USD",
                                 "portfolio_total":"USD"},
            "price_labels":prices.labels,"holdings_source_labels":holdings.labels,
            "aligned_holdings":holdings.align(prices.labels).values,
            "position_values":dict(zip(positions.labels,positions.values)),
            "portfolio_total_USD":math.fsum(positions.values),
            "invalid_positional_total_USD":incorrect,
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
