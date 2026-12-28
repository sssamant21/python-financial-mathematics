"""Book 02 Section 19.3: linear first-order financial equations."""

import json
from collections.abc import Sequence
from fractions import Fraction
from section_19_02 import _scaled_exponential, finite as finite
from section_19_08 import (
    _continuous_balance,
    _euler_balance,
    depletion_time as _withdrawal_depletion,
)


def account(initial: float, rate: float, flow: float, years: float) -> float:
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


def depletion_time(initial: float, rate: float, withdrawal: float) -> float | None:
    a, r, w = (
        finite(v, n)
        for v, n in ((initial, "initial"), (rate, "rate"), (withdrawal, "withdrawal"))
    )
    if a <= 0 or r < 0 or w <= 0:
        raise ValueError("requires positive balance and withdrawal, nonnegative rate")
    return _withdrawal_depletion(a, r, w)


def variable_rate_no_flow(
    initial: float, base: float, slope: float, years: float
) -> float:
    a, r, b, t = (
        finite(v, n)
        for v, n in (
            (initial, "initial"),
            (base, "base"),
            (slope, "slope"),
            (years, "years"),
        )
    )
    if t < 0:
        raise ValueError("years must be nonnegative")
    time = Fraction(t)
    exponent = Fraction(r) * time + Fraction(b) * time**2 / 2
    return _scaled_exponential(a, exponent, reject_underflow=False)


def piecewise_account(
    initial: float, rate: float, segments: Sequence[Sequence[float]]
) -> float:
    a = finite(initial, "initial")
    r = finite(rate, "rate")
    if not isinstance(segments, (tuple, list)):
        raise TypeError("segments must be a list or tuple")
    for segment in segments:
        if not isinstance(segment, (tuple, list)) or len(segment) != 2:
            raise ValueError("each segment requires (flow, years)")
        flow, years = segment
        a = account(a, r, flow, years)
    return a


def euler_account(
    initial: float, rate: float, flow: float, years: float, steps: int
) -> float:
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
    return _euler_balance(a, r, u, t, steps, reject_underflow=False)


def assessment() -> dict[str, float]:
    exact = account(1000, 0.04, 200, 5)
    crossing = depletion_time(1000, 0.04, 100)
    if crossing is None:
        raise ArithmeticError("expected finite depletion for this example")
    euler = {n: euler_account(1000, 0.04, 200, 5, n) for n in (10, 20, 40)}
    return {
        "constant_flow_balance": exact,
        "zero_rate_balance": account(1000, 0, 200, 5),
        "small_rate_balance": account(1000, 1e-8, 200, 5),
        "negative_small_rate_balance": account(1000, -1e-8, 200, 5),
        "depletion_time": crossing,
        "depletion_residual": account(1000, 0.04, -100, crossing),
        "piecewise_at_switch": piecewise_account(1000, 0.04, [(100, 2)]),
        "time_varying_rate_balance": variable_rate_no_flow(1000, 0.03, 0.002, 5),
        "piecewise_balance": piecewise_account(1000, 0.04, [(100, 2), (200, 3)]),
        **{f"euler_{n}": x for n, x in euler.items()},
        **{f"euler_absolute_error_{n}": abs(x - exact) for n, x in euler.items()},
        "runtime_certified": False,
        "independent_review_completed": False,
    }


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
