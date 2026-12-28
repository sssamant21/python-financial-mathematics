"""Book 02 Section 19.4: equilibria and local stability."""

import json
import math
from decimal import (
    Context,
    Decimal,
    localcontext,
    ROUND_HALF_EVEN,
    InvalidOperation,
    DivisionByZero,
    Overflow,
)
from fractions import Fraction
from typing import Literal, TypedDict
from section_19_02 import logistic as _logistic, finite as finite


class Equilibrium(TypedDict):
    state: float
    derivative: float
    classification: str


class Assessment(TypedDict):
    mean_reverting_balance: float
    mean_reversion_half_life: float
    withdrawal_threshold: float
    withdrawal_threshold_classification: str
    withdrawal_directions: list[str]
    logistic_equilibria: list[Equilibrium]
    logistic_balance: float
    logistic_directions: list[str]
    cubic_derivative_test: str
    cubic_directions: list[str]
    square_derivative_test: str
    square_directions: list[str]
    runtime_certified: bool
    independent_review_completed: bool


def classify_derivative(derivative: float) -> str:
    d = finite(derivative, "derivative")
    if d < 0:
        return "locally_asymptotically_stable"
    if d > 0:
        return "unstable"
    return "inconclusive"


def mean_reversion(initial: float, target: float, speed: float, years: float) -> float:
    a, target, k, t = (
        finite(v, n)
        for v, n in (
            (initial, "initial"),
            (target, "target"),
            (speed, "speed"),
            (years, "years"),
        )
    )
    if k <= 0 or t < 0:
        raise ValueError("speed must be positive and years nonnegative")
    if t == 0 or a == target:
        return a
    with localcontext(
        Context(
            prec=1800,
            rounding=ROUND_HALF_EVEN,
            Emin=-999999,
            Emax=999999,
            capitals=1,
            clamp=0,
            flags=[],
            traps=[InvalidOperation, DivisionByZero, Overflow],
        )
    ):
        exponent = Decimal(k) * Decimal(t)
        if exponent > 2000:
            # Even the largest finite endpoint difference cannot affect
            # rounding at this decay scale.
            return target if target else math.copysign(0.0, a)
        start, end = Decimal(a), Decimal(target)
        return float(end + (start - end) * (-exponent).exp())


def half_life(speed: float) -> float:
    k = finite(speed, "speed")
    if k <= 0:
        raise ValueError("speed must be positive")
    with localcontext(
        Context(
            prec=100,
            rounding=ROUND_HALF_EVEN,
            Emin=-999999,
            Emax=999999,
            capitals=1,
            clamp=0,
            flags=[],
            traps=[InvalidOperation, DivisionByZero, Overflow],
        )
    ):
        return finite(float(Decimal(2).ln() / Decimal(k)), "half-life")


def account_equilibrium(
    rate: float, flow: float
) -> float | Literal["all_states"] | None:
    r, u = finite(rate, "rate"), finite(flow, "flow")
    if r == 0:
        return None if u != 0 else "all_states"
    state = finite(-u / r, "equilibrium")
    if u != 0 and state == 0:
        raise ValueError("nonzero equilibrium underflows floating-point range")
    return state


def account_direction(balance: float, rate: float, flow: float) -> str:
    """Compare the exact represented inputs before rounding the velocity."""
    a, r, u = (
        Fraction(finite(balance, "balance")),
        Fraction(finite(rate, "rate")),
        Fraction(finite(flow, "flow")),
    )
    velocity = r * a + u
    return phase_direction((velocity > 0) - (velocity < 0))


def logistic_equilibria(rate: float, capacity: float) -> list[Equilibrium]:
    r, k = finite(rate, "rate"), finite(capacity, "capacity")
    if r <= 0 or k <= 0:
        raise ValueError("rate and capacity must be positive")
    return [
        {"state": 0.0, "derivative": r, "classification": classify_derivative(r)},
        {"state": k, "derivative": -r, "classification": classify_derivative(-r)},
    ]


def logistic(initial: float, rate: float, capacity: float, years: float) -> float:
    return _logistic(initial, rate, capacity, years)


def phase_direction(value: float) -> str:
    x = finite(value, "velocity")
    return "right" if x > 0 else ("left" if x < 0 else "equilibrium")


def assessment() -> Assessment:
    threshold = account_equilibrium(0.04, -100)
    if not isinstance(threshold, float):
        raise ArithmeticError("expected a unique withdrawal threshold")
    pair = (-1.0, 1.0)
    return {
        "mean_reverting_balance": mean_reversion(1200, 1000, 0.5, 2),
        "mean_reversion_half_life": half_life(0.5),
        "withdrawal_threshold": threshold,
        "withdrawal_directions": [
            account_direction(x, 0.04, -100) for x in (2000.0, 3000.0)
        ],
        "withdrawal_threshold_classification": classify_derivative(0.04),
        "logistic_equilibria": logistic_equilibria(0.4, 1000),
        "logistic_balance": logistic(200, 0.4, 1000, 5),
        "logistic_directions": [
            phase_direction(0.4 * x * (1 - x / 1000)) for x in (500.0, 1500.0)
        ],
        "cubic_derivative_test": classify_derivative(0),
        "cubic_directions": [phase_direction(-(x**3)) for x in pair],
        "square_derivative_test": classify_derivative(0),
        "square_directions": [phase_direction(x * x) for x in pair],
        "runtime_certified": False,
        "independent_review_completed": False,
    }


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
