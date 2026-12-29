"""Section 11.9: labeled portfolio exposure calculator capstone."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

from collections.abc import Sequence
from typing import TypedDict


class ScenarioResult(TypedDict):
    pnl_USD: float
    nav_return_contribution: float


class PolicyReport(TypedDict):
    feasible: bool
    breaches: list[str]
    limits: dict[str, float]
    comparison_tolerances: dict[str, float]


class Report(TypedDict):
    assets: list[str]
    nav_USD: float
    supplied_cash_USD: float | None
    position_values_USD: dict[str, float]
    weights: dict[str, float]
    signed_risky_position_value_USD: float
    unexplained_nav_difference_USD: float
    exposures: dict[str, float]
    scenarios: dict[str, ScenarioResult]
    policy: PolicyReport
    assumptions: str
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


@dataclass(frozen=True)
class Policy:
    gross_cap: float=1.0
    absolute_name_cap: float=0.6
    max_unexplained_nav_gap_usd: float=40000.0
    def __post_init__(self) -> None:
        for key in ("gross_cap","absolute_name_cap","max_unexplained_nav_gap_usd"):
            value=finite(getattr(self,key),key)
            if value<0:
                raise ValueError(f"{key} must be nonnegative")
            object.__setattr__(self,key,value)

def _report(value: Fraction, name: str) -> float:
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise ValueError(f"{name} outside reportable float range")
    return result

def calculate(
    prices: Vector, holdings: Vector, nav: float, scenarios: dict[str, Vector],
    policy: Policy = Policy(), *, cash_usd: float | None = None,
) -> Report:
    if not isinstance(prices,Vector) or not isinstance(holdings,Vector):
        raise TypeError("prices and holdings must be vectors")
    if prices.axis != "asset" or holdings.axis != "asset":
        raise ValueError("expected asset axes")
    if prices.unit!="USD/share" or holdings.unit!="shares":
        raise ValueError("expected USD/share prices and shares holdings")
    if not isinstance(policy,Policy):
        raise TypeError("expected Policy")
    nav=finite(nav,"NAV")
    if nav<=0:
        raise ValueError("NAV must be positive")
    holdings=holdings.align(prices.labels)
    if type(scenarios) is not dict or not scenarios:
        raise ValueError("nonempty scenario mapping required")
    aligned_scenarios: dict[str, Vector] = {}
    for name,returns in scenarios.items():
        if type(name) is not str or not name.strip() or not isinstance(returns,Vector):
            raise ValueError("scenario name and vector required")
        if returns.unit!="simple_return":
            raise ValueError("scenario unit must be simple_return")
        if returns.axis != "asset":
            raise ValueError("scenario requires asset axis")
        aligned_scenarios[name] = returns.align(prices.labels)
    cash = None if cash_usd is None else finite(cash_usd, "cash USD")
    exact_nav=Fraction(nav)
    exact_values=tuple(Fraction(p)*Fraction(q) for p,q in zip(prices.values,holdings.values))
    exact_weights=tuple(v/exact_nav for v in exact_values)
    exact_signed=sum(exact_values, Fraction(0))
    exact_long=sum((w for w in exact_weights if w > 0), Fraction(0))
    exact_short=sum((-w for w in exact_weights if w < 0), Fraction(0))
    exact_gross=exact_long+exact_short
    exact_net=exact_long-exact_short
    exact_gap = exact_nav - exact_signed - Fraction(0 if cash is None else cash)
    values=tuple(_report(x,"position value") for x in exact_values)
    weights=tuple(_report(x,"weight") for x in exact_weights)
    signed=_report(exact_signed,"signed position value")
    long=_report(exact_long,"long exposure")
    short=_report(exact_short,"short exposure")
    gross=_report(exact_gross,"gross exposure")
    net=_report(exact_net,"net exposure")
    gap=_report(exact_gap,"NAV reconciliation difference")
    breaches=[]
    tolerance=1e-10
    gap_tolerance=1e-8
    if exact_gross>Fraction(policy.gross_cap)+Fraction(tolerance):
        breaches.append("gross_cap")
    for label,w in zip(prices.labels,exact_weights):
        if abs(w)>Fraction(policy.absolute_name_cap)+Fraction(tolerance):
            breaches.append("absolute_name_cap:"+label)
    if abs(exact_gap)>Fraction(policy.max_unexplained_nav_gap_usd)+Fraction(gap_tolerance):
        breaches.append("unexplained_nav_gap")
    scenario_results: dict[str, ScenarioResult] = {}
    for name, aligned in aligned_scenarios.items():
        exact_pnl=sum((v*Fraction(r) for v,r in zip(exact_values,aligned.values,strict=True)), Fraction(0))
        pnl=_report(exact_pnl,"scenario PnL")
        scenario_results[name]={"pnl_USD":pnl,"nav_return_contribution":_report(exact_pnl/exact_nav,"NAV return contribution")}
    return {"assets":list(prices.labels), "nav_USD":nav, "supplied_cash_USD":cash,
            "position_values_USD":dict(zip(prices.labels,values)),
            "weights":dict(zip(prices.labels,weights)),
            "signed_risky_position_value_USD":signed,
            "unexplained_nav_difference_USD":gap,
            "exposures":{"net":net,"gross":gross,"long":long,"short":short},
            "scenarios":scenario_results,
            "policy":{"feasible":not breaches,"breaches":breaches,
                      "limits":{"gross_cap":policy.gross_cap,
                                "absolute_name_cap":policy.absolute_name_cap,
                                "max_unexplained_nav_gap_usd":policy.max_unexplained_nav_gap_usd},
                      "comparison_tolerances":{"exposure":tolerance,"nav_gap_USD":gap_tolerance}},
            "assumptions":"USD, static holdings and simple returns. NAV is supplied independently. Explicit cash earns zero and is excluded from risky exposures. Any residual gap remains unclassified.",
            "runtime_certified":False,"independent_review_completed":False}

def assessment() -> Report:
    prices=Vector(("ALPHA","BETA","GAMMA"),(100,50,25),"USD/share")
    holdings=Vector(("GAMMA","ALPHA","BETA"),(800,500,-200),"shares")
    scenarios={
        "A":Vector(("GAMMA","ALPHA","BETA"),(0.04,0.02,-0.01),"simple_return"),
        "B":Vector(("BETA","GAMMA","ALPHA"),(0.02,-0.01,-0.03),"simple_return")}
    return calculate(prices,holdings,100000,scenarios)

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
