"""Section 11.10: comprehensive Chapter 11 assessment."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict


class PortfolioReport(TypedDict):
    values_USD: dict[str, float]
    weights: dict[str, float]
    net: float
    gross: float
    long: float
    short: float
    unexplained_nav_gap_USD: float
    scenario_pnl_USD: float
    nav_return_contribution: float


class Assessment(TypedDict):
    vector_sum: tuple[float, ...]
    l1_norm: float
    l2_norm: float
    linf_norm: float
    projection: tuple[float, ...]
    portfolio: PortfolioReport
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


def add(a: Vector, b: Vector) -> Vector:
    if a.axis != b.axis:
        raise ValueError("axis mismatch")
    if a.unit!=b.unit:
        raise ValueError("unit mismatch")
    aligned=b.align(a.labels)
    return Vector(a.labels,tuple(finite(x+y,"sum") for x,y in zip(a.values,aligned.values)),a.unit,a.axis)

def norm(a: Vector, kind: str = "l2") -> float:
    if kind=="l1":
        return _report(sum((abs(Fraction(x)) for x in a.values), Fraction()), "norm")
    if kind=="l2":
        return finite(math.hypot(*a.values),"norm")
    if kind=="linf":
        return finite(max(abs(x) for x in a.values),"norm")
    raise ValueError("unsupported norm")

def project(x: Vector, d: Vector) -> Vector:
    if x.axis != d.axis:
        raise ValueError("axis mismatch")
    if d.unit!="dimensionless":
        raise ValueError("direction must be dimensionless")
    aligned=d.align(x.labels)
    exact=tuple(map(Fraction,aligned.values))
    denominator=sum(v*v for v in exact)
    if not denominator:
        raise ValueError("zero direction")
    scalar=sum(Fraction(v)*d for v,d in zip(x.values,exact))/denominator
    return Vector(x.labels,tuple(_report(scalar*v,"projection") for v in exact),x.unit,x.axis)

def _report(value: Fraction | int, name: str) -> float:
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise ValueError(f"{name} outside reportable float range")
    return result

def portfolio(prices: Vector, holdings: Vector, nav: float, returns: Vector) -> PortfolioReport:
    if any(v.axis != "asset" for v in (prices, holdings, returns)):
        raise ValueError("portfolio inputs require asset axes")
    if prices.unit!="USD/share" or holdings.unit!="shares" or returns.unit!="simple_return":
        raise ValueError("incorrect financial units")
    nav=finite(nav,"NAV")
    if nav<=0:
        raise ValueError("NAV must be positive")
    q=holdings.align(prices.labels)
    r=returns.align(prices.labels)
    values=tuple(Fraction(p)*Fraction(h) for p,h in zip(prices.values,q.values))
    exact_nav=Fraction(nav)
    weights=tuple(v/exact_nav for v in values)
    signed=sum(values)
    long=sum(max(w,Fraction()) for w in weights)
    short=sum(max(-w,Fraction()) for w in weights)
    pnl=sum(v*Fraction(ret) for v,ret in zip(values,r.values))
    return {"values_USD":dict(zip(prices.labels,(_report(v,"position value") for v in values))),
            "weights":dict(zip(prices.labels,(_report(w,"weight") for w in weights))),
            "net":_report(sum(weights),"net"),"gross":_report(long+short,"gross"),
            "long":_report(long,"long"),"short":_report(short,"short"),
            "unexplained_nav_gap_USD":_report(exact_nav-signed,"NAV gap"),
            "scenario_pnl_USD":_report(pnl,"P&L"),"nav_return_contribution":_report(pnl/exact_nav,"return contribution")}

def assessment() -> Assessment:
    a=Vector(("A","B","C"),(2,-1,3),"units")
    b=Vector(("C","A","B"),(1,-4,5),"units")
    projection=project(Vector(("X","Y"),(4,2),"USD"),
                       Vector(("Y","X"),(1,1),"dimensionless"))
    prices=Vector(("ALPHA","BETA","GAMMA"),(100,50,25),"USD/share")
    holdings=Vector(("GAMMA","ALPHA","BETA"),(800,500,-200),"shares")
    returns=Vector(("BETA","GAMMA","ALPHA"),(-0.01,0.04,0.02),"simple_return")
    return {"vector_sum":add(a,b).values,
            "l1_norm":norm(a,"l1"),"l2_norm":norm(a,"l2"),"linf_norm":norm(a,"linf"),
            "projection":projection.values,
            "portfolio":portfolio(prices,holdings,100000,returns),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
