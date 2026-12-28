"""Book 02 Section 20.2: known-value and analytic benchmarks (draft)."""

import json
from typing import TypedDict
import math
from fractions import Fraction
from _valuation_math import (
    scaled_exponential as _scaled_valuation,
    nominal_to_continuous as _nominal_conversion,
)
from _continuous_account import (
    account as _account_balance,
    depletion_time as _account_depletion,
)

from _valuation_math import finite as finite


class Assessment(TypedDict):
    present_value: float
    continuous_equivalent_rate: float
    nominal_one_year_growth: float
    continuous_one_year_growth: float
    annuity_explicit: float
    annuity_closed: float
    continuous_account: float
    depletion_time: float | None
    linear_system_solution: tuple[float, float]
    runtime_certified: bool
    independent_review_completed: bool


def present_value(flow: object, rate: object, years: object) -> float:
    f, r, t = (
        finite(v, n) for v, n in ((flow, "flow"), (rate, "rate"), (years, "years"))
    )
    if t < 0:
        raise ValueError("years must be nonnegative")
    return _scaled_valuation(f, -Fraction(r) * Fraction(t))


def nominal_to_continuous(nominal: object, frequency: object) -> float:
    j = finite(nominal, "nominal")
    if type(frequency) is not int or frequency < 1:
        raise ValueError("invalid nominal rate or frequency")
    return _nominal_conversion(j, frequency)


def _annuity_float(value: Fraction) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError("annuity outside floating-point range") from exc
    if not math.isfinite(result) or (value and result == 0):
        raise ValueError("annuity outside floating-point range")
    return result


def annuity_explicit(payment: object, period_rate: object, periods: object) -> float:
    c, i = finite(payment, "payment"), finite(period_rate, "period_rate")
    if type(periods) is not int or periods < 0 or i <= -1:
        raise ValueError("invalid periods or rate")
    if periods == 0 or c == 0:
        return 0.0
    gross = 1 + Fraction(i)
    term = Fraction(c)
    total = Fraction(0)
    for _ in range(periods):
        term /= gross
        total += term
    return _annuity_float(total)


def annuity_closed(payment: object, period_rate: object, periods: object) -> float:
    c, i = finite(payment, "payment"), finite(period_rate, "period_rate")
    if type(periods) is not int or periods < 0 or i <= -1:
        raise ValueError("invalid periods or rate")
    if periods == 0 or c == 0:
        return 0.0
    if i == 0:
        return _annuity_float(Fraction(c) * periods)
    # Exact represented-input benchmark; integer sizes grow with periods.
    gross = 1 + Fraction(i)
    return _annuity_float(Fraction(c) * (1 - gross ** (-periods)) / Fraction(i))


def account(initial: object, rate: object, flow: object, years: object) -> float:
    a, r, u, t = (
        finite(v, n)
        for v, n in (
            (initial, "initial"),
            (rate, "rate"),
            (flow, "flow"),
            (years, "years"),
        )
    )
    if t < 0:
        raise ValueError("years must be nonnegative")
    return _account_balance(a, r, u, t)


def depletion_time(initial: object, rate: object, withdrawal: object) -> float | None:
    a, r, w = (
        finite(v, n)
        for v, n in ((initial, "initial"), (rate, "rate"), (withdrawal, "withdrawal"))
    )
    if a < 0 or w < 0:
        raise ValueError("initial and withdrawal must be nonnegative")
    return _account_depletion(a, r, w)


def solve_two_by_two(
    a: object, b: object, c: object, d: object, y1: object, y2: object
) -> tuple[float, float]:
    values = (
        finite(v, n)
        for v, n in ((a, "a"), (b, "b"), (c, "c"), (d, "d"), (y1, "y1"), (y2, "y2"))
    )
    aa, bb, cc, dd, u, v = map(Fraction, values)
    det = aa * dd - bb * cc
    if det == 0:
        raise ValueError("singular system")
    exact = ((dd * u - bb * v) / det, (aa * v - cc * u) / det)
    try:
        result = float(exact[0]), float(exact[1])
    except OverflowError as exc:
        raise ValueError("solution outside floating-point range") from exc
    if any(not math.isfinite(f) or (q and f == 0) for q, f in zip(exact, result)):
        raise ValueError("solution outside floating-point range")
    return result


def assessment() -> Assessment:
    rc = nominal_to_continuous(0.06, 12)
    return {
        "present_value": present_value(1000, 0.05, 2),
        "continuous_equivalent_rate": rc,
        "nominal_one_year_growth": (1 + 0.06 / 12) ** 12,
        "continuous_one_year_growth": math.exp(rc),
        "annuity_explicit": annuity_explicit(100, 0.005, 24),
        "annuity_closed": annuity_closed(100, 0.005, 24),
        "continuous_account": account(1000, 0.04, 200, 5),
        "depletion_time": depletion_time(1000, 0.04, 100),
        "linear_system_solution": solve_two_by_two(2, 1, 1, 3, 5, 7),
        "runtime_certified": False,
        "independent_review_completed": False,
    }


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
