"""Book 02 Section 19.5: Euler time stepping and diagnostics."""

import json
import math
from fractions import Fraction
from section_19_08 import _continuous_balance

from collections.abc import Callable, Iterator
from typing import TypedDict
from section_19_02 import finite as finite


class Result(TypedDict):
    final_state: float
    final_time: float
    steps: int
    step_size: float
    min_step_size: float
    max_step_size: float
    status: str


class Comparison(Result):
    signed_error: float
    absolute_error: float


class Assessment(TypedDict):
    growth_reference: float
    growth_euler: dict[str, Comparison]
    growth_error_ratios: dict[str, float]
    account_reference: float
    account_euler_40: Comparison
    decay_amplification_h025: float
    decay_amplification_h075: float
    decay_amplification_h125: float
    decay_states: dict[str, list[float]]
    runtime_certified: bool
    independent_review_completed: bool


def euler(
    f: Callable[[float, float], float], initial: float, horizon: float, steps: int
) -> Result:
    y, t = finite(initial, "initial"), finite(horizon, "horizon")
    if t < 0 or type(steps) is not int or steps < 1:
        raise ValueError("horizon must be nonnegative; steps positive integer")
    if t == 0:
        return {
            "final_state": y,
            "final_time": 0.0,
            "steps": 0,
            "step_size": 0.0,
            "min_step_size": 0.0,
            "max_step_size": 0.0,
            "status": "completed",
        }
    nominal = Fraction(t) / steps
    message = "Euler grid has non-increasing endpoints"
    if nominal < Fraction(math.ulp(0.0)):
        raise ValueError(message)

    def intervals() -> Iterator[tuple[float, float]]:
        left = 0.0
        for n in range(1, steps + 1):
            right = float(n * nominal)
            yield left, right
            left = right

    if any(right <= left for left, right in intervals()):
        raise ValueError(message)
    shortest, longest = Fraction(t), Fraction(0)
    for left, right in intervals():
        width = Fraction(right) - Fraction(left)
        slope = finite(f(left, y), "derivative")
        try:
            y = float(Fraction(y) + width * Fraction(slope))
        except OverflowError as exc:
            raise ValueError("Euler state outside floating-point range") from exc
        shortest, longest = min(shortest, width), max(longest, width)
    return {
        "final_state": y,
        "final_time": t,
        "steps": steps,
        "step_size": float(nominal),
        "min_step_size": float(shortest),
        "max_step_size": float(longest),
        "status": "completed",
    }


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
    if t == 0:
        return a
    return _continuous_balance(a, r, u, t, reject_underflow=False)


def _amplification_factor(lam: float, step: float) -> Fraction:
    h = finite(step, "step")
    if h <= 0:
        raise ValueError("step must be positive")
    return 1 + Fraction(h) * Fraction(lam)


def linear_amplification(rate: float, step: float) -> float:
    factor = _amplification_factor(finite(rate, "rate"), step)
    try:
        return float(factor)
    except OverflowError as exc:
        raise ValueError("amplification outside floating-point range") from exc


def stable_linear_decay(rate: float, step: float) -> bool:
    lam = finite(rate, "rate")
    if lam >= 0:
        raise ValueError("requires a negative decay rate")
    return abs(_amplification_factor(lam, step)) < 1


def compare(result: Result, reference: float) -> Comparison:
    error = result["final_state"] - reference
    return {**result, "signed_error": error, "absolute_error": abs(error)}


def decay_path(h: float) -> list[float]:
    states: list[float] = []

    def derivative(t: float, y: float) -> float:
        states.append(y)
        return -2 * y

    result = euler(derivative, 1.0, 4 * h, 4)
    return [*states, result["final_state"]]


def assessment() -> Assessment:
    exact = exact_account(1000, 0.05, 0, 2)
    simulations = {
        str(n): compare(euler(lambda t, y: 0.05 * y, 1000, 2, n), exact)
        for n in (10, 20, 40)
    }
    ratios = {
        f"{n}_to_{2*n}": simulations[str(n)]["absolute_error"]
        / simulations[str(2 * n)]["absolute_error"]
        for n in (10, 20)
    }
    account_exact = exact_account(1000, 0.04, 200, 5)
    return {
        "growth_reference": exact,
        "growth_euler": simulations,
        "growth_error_ratios": ratios,
        "account_reference": account_exact,
        "account_euler_40": compare(
            euler(lambda t, y: 0.04 * y + 200, 1000, 5, 40), account_exact
        ),
        "decay_states": {str(h): decay_path(h) for h in (0.25, 0.5, 0.75, 1.0, 1.25)},
        "decay_amplification_h025": linear_amplification(-2, 0.25),
        "decay_amplification_h075": linear_amplification(-2, 0.75),
        "decay_amplification_h125": linear_amplification(-2, 1.25),
        "runtime_certified": False,
        "independent_review_completed": False,
    }


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
