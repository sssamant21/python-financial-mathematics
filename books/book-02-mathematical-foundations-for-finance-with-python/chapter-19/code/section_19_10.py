"""Book 02 Section 19.10: cumulative Chapter 19 analytical and numerical lab."""

import json
from fractions import Fraction
from typing import TypedDict
import math
from section_19_09 import simulate, Report
from section_19_08 import (
    finite as finite,
    nominal_to_continuous,
    _continuous_balance,
    continuous_contributions as _continuous_account,
    depletion_time as _account_depletion,
    euler_account as _euler_account,
    rk4_account as _rk4_account,
)


class Target(TypedDict):
    equilibrium: float
    classification: str
    half_life: float
    balance_at_half_life: float
    balance_at_year_five: float


class Assessment(TypedDict):
    applied_target_adjustment: Target
    applied_jump_timing: dict[str, float]
    exact_growth: float
    convergence: dict[str, dict[str, float]]
    contributions: float
    withdrawal_equilibrium: float
    withdrawal_equilibrium_classification: str
    mean_reversion_half_life: float
    depletion_time: float
    terminal_simulation: Report
    equivalent_continuous_rate: float
    deposit_at_year_two: float
    runtime_certified: bool
    independent_review_completed: bool


def exact_account(initial: float, rate: float, flow: float, years: float) -> float:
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
    return _continuous_account(a, r, u, t)


def classify_equilibrium(derivative: float) -> str:
    d = finite(derivative, "derivative")
    return "asymptotically_stable" if d < 0 else "unstable" if d > 0 else "inconclusive"


def euler(initial: float, rate: float, flow: float, years: float, steps: int) -> float:
    a, r, u, t = (
        finite(v, n)
        for v, n in (
            (initial, "initial"),
            (rate, "rate"),
            (flow, "flow"),
            (years, "years"),
        )
    )
    if t < 0 or type(steps) is not int or steps < 1:
        raise ValueError("invalid years or step count")
    return _euler_account(a, r, u, t, steps)


def rk4(initial: float, rate: float, flow: float, years: float, steps: int) -> float:
    a, r, u, t = (
        finite(v, n)
        for v, n in (
            (initial, "initial"),
            (rate, "rate"),
            (flow, "flow"),
            (years, "years"),
        )
    )
    if t < 0 or type(steps) is not int or steps < 1:
        raise ValueError("invalid years or step count")
    return _rk4_account(a, r, u, t, steps)


def depletion_time(initial: float, rate: float, withdrawal: float) -> float | None:
    a, r, w = (
        finite(v, n)
        for v, n in ((initial, "initial"), (rate, "rate"), (withdrawal, "withdrawal"))
    )
    if a < 0 or w < 0:
        raise ValueError("balance and withdrawal must be nonnegative")
    return _account_depletion(a, r, w)


def deposit_at(
    initial: float, rate: float, deposit: float, deposit_year: float, horizon: float
) -> float:
    a, r, j, tj, T = (
        finite(v, n)
        for v, n in (
            (initial, "initial"),
            (rate, "rate"),
            (deposit, "deposit"),
            (deposit_year, "deposit_year"),
            (horizon, "horizon"),
        )
    )
    if not (0 <= tj <= T):
        raise ValueError("deposit time must be within horizon")
    after = finite(exact_account(a, r, 0, tj) + j, "post-transfer balance")
    # Retain the interval between represented timestamps, even if T-tj rounds to T.
    remaining = Fraction(T) - Fraction(tj)
    if remaining == T - tj:
        return exact_account(after, r, 0, T - tj)
    return _continuous_balance(after, r, 0.0, remaining)


def assessment() -> Assessment:
    exact = exact_account(1000, 0.05, 0, 2)
    crossing = depletion_time(1000, 0.04, 100)
    if crossing is None:
        raise ArithmeticError("expected finite depletion")
    comparisons: dict[str, dict[str, float]] = {}
    for n in (10, 20, 40):
        e = euler(1000, 0.05, 0, 2, n)
        k = rk4(1000, 0.05, 0, 2, n)
        comparisons[str(n)] = {
            "euler": e,
            "rk4": k,
            "euler_absolute_error": abs(e - exact),
            "rk4_absolute_error": abs(k - exact),
        }
        if n > 10:
            for method in ("euler", "rk4"):
                key = method + "_absolute_error"
                if comparisons[str(n)][key]:
                    comparisons[str(n)][method + "_ratio"] = (
                        comparisons[str(n // 2)][key] / comparisons[str(n)][key]
                    )
    target_speed, target, initial = 0.6, 5000.0, 3000.0
    half_life = math.log(2) / target_speed
    target_flow = target_speed * target
    early = deposit_at(1000, 0.05, 500, 1, 5)
    late = deposit_at(1000, 0.05, 500, 3, 5)
    return {
        "applied_target_adjustment": {
            "equilibrium": target,
            "classification": classify_equilibrium(-target_speed),
            "half_life": half_life,
            "balance_at_half_life": exact_account(
                initial, -target_speed, target_flow, half_life
            ),
            "balance_at_year_five": exact_account(
                initial, -target_speed, target_flow, 5
            ),
        },
        "applied_jump_timing": {
            "deposit": 500.0,
            "horizon": 5.0,
            "deposit_year_one": early,
            "deposit_year_three": late,
            "earlier_minus_later": early - late,
        },
        "exact_growth": exact,
        "convergence": comparisons,
        "contributions": exact_account(1000, 0.04, 200, 5),
        "withdrawal_equilibrium": 100 / 0.04,
        "withdrawal_equilibrium_classification": classify_equilibrium(0.04),
        "mean_reversion_half_life": math.log(2) / 0.5,
        "depletion_time": crossing,
        "terminal_simulation": simulate(1000, 0.04, -100, 20),
        "equivalent_continuous_rate": nominal_to_continuous(0.06, 12),
        "deposit_at_year_two": deposit_at(1000, 0.05, 200, 2, 5),
        "runtime_certified": False,
        "independent_review_completed": False,
    }


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
