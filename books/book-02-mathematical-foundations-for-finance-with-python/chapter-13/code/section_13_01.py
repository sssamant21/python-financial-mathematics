"""Book 02 Section 13.1: labeled two-factor span and financial feasibility."""
import json
import math

from collections.abc import Sequence
from fractions import Fraction
from typing import TypedDict

Labels = tuple[str, str]
Pair = tuple[float, float]


class Result(TypedDict):
    in_span: bool
    unique: bool
    positions: dict[str, float] | None
    long_only_feasible: bool | None
    near_singular: bool
    tolerance: float
    runtime_certified: bool


class Assessment(TypedDict):
    independent: Result
    requires_short: Result
    redundant_attainable: Result
    redundant_unattainable: Result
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


def labels(values: Sequence[str], name: str) -> Labels:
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


def aligned(source: Sequence[str], values: Sequence[float], target: Sequence[str]) -> Pair:
    keys = labels(source, "source factors")
    order = labels(target, "target factors")
    if set(keys) != set(order):
        raise ValueError("factor labels mismatch")
    mapping = dict(zip(keys, _pair(values), strict=True))
    return mapping[order[0]], mapping[order[1]]


def _quantity(value: Fraction) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError("quantity outside float range") from exc
    if not math.isfinite(result) or (value and result == 0):
        raise ValueError("quantity not reportable as a float")
    return result


def classify(factors: Sequence[str], instruments: Sequence[str], rows: Sequence[Sequence[float]],
             target_labels: Sequence[str], target_values: Sequence[float],
             long_only: bool = False, tolerance: float = 1e-10) -> Result:
    axes = labels(factors, "factors")
    names = labels(instruments, "instruments")
    _require_sequence(rows)
    data = tuple(_pair(row) for row in rows)
    if len(data) != 2:
        raise ValueError("matrix must be 2x2")
    if type(long_only) is not bool:
        raise TypeError("long_only must be boolean")
    tol = finite(tolerance, "tolerance")
    if not 0 < tol < 1:
        raise ValueError("invalid tolerance")

    # Exact algebra for the represented inputs. The cutoff only flags sensitivity.
    u, v = map(Fraction, data[0])
    w, z = map(Fraction, data[1])
    p, q = map(Fraction, aligned(target_labels, target_values, axes))
    det = u*z - v*w
    scale = max(abs(u), abs(v), abs(w), abs(z))
    positions = None
    if det:
        x, y = (p*z - v*q)/det, (u*q - p*w)/det
        positions = {names[0]: _quantity(x), names[1]: _quantity(y)}
        member = True
        feasible = x >= 0 and y >= 0
    elif not scale:
        member = feasible = p == q == 0
    else:
        # Rank one: both augmented minors must vanish. For a nonzero
        # target at least one generator must point along the target ray.
        member = u*q == w*p and v*q == z*p
        feasible = member and ((p == q == 0) or u*p + w*q > 0 or v*p + z*q > 0)
    return {"in_span": member, "unique": det != 0, "positions": positions,
            "long_only_feasible": feasible if long_only else None,
            "near_singular": 0 < abs(det) <= Fraction(tol)*scale*scale,
            "tolerance": tol, "runtime_certified": False}


def assessment() -> Assessment:
    independent=((2,1),(1,-1))
    redundant=((1,2),(2,4))
    return {"independent":classify(("RATE","CREDIT"),("BOND_A","BOND_B"),independent,
                                   ("CREDIT","RATE"),(1,5),True),
            "requires_short":classify(("RATE","CREDIT"),("BOND_A","BOND_B"),independent,
                                      ("RATE","CREDIT"),(0,3),True),
            "redundant_attainable":classify(("RATE","CREDIT"),("HEDGE_A","HEDGE_B"),redundant,
                                            ("RATE","CREDIT"),(3,6),True),
            "redundant_unattainable":classify(("RATE","CREDIT"),("HEDGE_A","HEDGE_B"),redundant,
                                              ("RATE","CREDIT"),(3,7),True),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
