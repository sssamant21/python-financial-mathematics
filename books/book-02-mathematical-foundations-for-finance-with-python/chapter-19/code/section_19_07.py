"""Book 02 Section 19.7: financial depletion, events and jump rules."""

import json
from collections.abc import Sequence
from typing import TypedDict
from fractions import Fraction
from section_19_08 import (
    finite as finite,
    _continuous_balance,
    _depletion_elapsed,
    depletion_time as _withdrawal_depletion,
)


class Result(TypedDict):
    status: str
    event_time: float | None
    final_time: float
    final_balance: float


class Assessment(TypedDict):
    depletion_positive_rate: float | None
    depletion_zero_rate: float | None
    depletion_negative_rate: float | None
    no_depletion: float | None
    jump_balance: Result
    terminal_depletion: Result
    linear_estimate: float
    threshold_times: dict[str, float | None]
    policy_examples: dict[str, Result]
    runtime_certified: bool
    independent_review_completed: bool


def account(initial: float, rate: float, withdrawal: float, years: float) -> float:
    a, r, w, t = (
        finite(v, n)
        for v, n in (
            (initial, "initial"),
            (rate, "rate"),
            (withdrawal, "withdrawal"),
            (years, "years"),
        )
    )
    if a < 0 or w < 0 or t < 0:
        raise ValueError("initial, withdrawal, and years must be nonnegative")
    return _account_transition(a, r, w, t)


def _account_transition(
    a: float, r: float, w: float, t: float | Fraction, *, reject_underflow: bool = False
) -> float:
    # Signed continuation remains internal; public account inputs are checked.
    return _continuous_balance(a, r, -w, t, reject_underflow=reject_underflow)


def depletion_time(initial: float, rate: float, withdrawal: float) -> float | None:
    a, r, w = (
        finite(v, n)
        for v, n in ((initial, "initial"), (rate, "rate"), (withdrawal, "withdrawal"))
    )
    if a < 0 or w < 0:
        raise ValueError("initial and withdrawal must be nonnegative")
    return _withdrawal_depletion(a, r, w)


def linear_crossing(t0: float, t1: float, y0: float, y1: float) -> float:
    a, b, ya, yb = (
        finite(v, n) for v, n in ((t0, "t0"), (t1, "t1"), (y0, "y0"), (y1, "y1"))
    )
    if b <= a or ya <= 0 or yb > 0:
        raise ValueError(
            "requires a positive-to-nonpositive crossing on an increasing interval"
        )
    left, right, positive, nonpositive = map(Fraction, (a, b, ya, yb))
    return float((right * positive - left * nonpositive) / (positive - nonpositive))


def simulate_jumps(
    initial: float,
    rate: float,
    withdrawal: float,
    horizon: float,
    jumps: Sequence[Sequence[float]],
    stop_at_depletion: bool = True,
) -> Result:
    a, r, w, T = (
        finite(v, n)
        for v, n in (
            (initial, "initial"),
            (rate, "rate"),
            (withdrawal, "withdrawal"),
            (horizon, "horizon"),
        )
    )
    if a < 0 or w < 0 or T < 0 or type(stop_at_depletion) is not bool:
        raise ValueError("invalid simulation inputs")
    if not isinstance(jumps, (list, tuple)):
        raise TypeError("jumps must be a sequence")
    events: list[tuple[float, float]] = []
    previous = -1.0
    for item in jumps:
        if not isinstance(item, (list, tuple)) or len(item) != 2:
            raise ValueError("jumps must be (time, amount) pairs")
        t, j = finite(item[0], "jump time"), finite(item[1], "jump amount")
        if t < 0 or t > T or t <= previous:
            raise ValueError("jump times must be unique, increasing and within horizon")
        events.append((t, j))
        previous = t
    current_time = 0.0
    # Policy: at t=0, apply scheduled jumps before checking depletion.
    for next_time, jump in events + [(T, 0.0)]:
        start = Fraction(current_time)
        dt = Fraction(next_time) - start
        if dt < 0:
            raise ValueError("unordered events")
        crossing = (
            _depletion_elapsed(a, r, w, for_order=True) if stop_at_depletion else None
        )
        elapsed = Fraction(crossing) if crossing is not None else None
        if elapsed is not None and elapsed < dt:
            event_at = float(start + elapsed)
            if event_at == 0 and elapsed > 0:
                raise ValueError("positive depletion time rounds to zero")
            return {
                "status": "depleted",
                "event_time": event_at,
                "final_time": event_at,
                "final_balance": 0.0,
            }
        # At exact coincidence, start the jump from mathematical zero.
        a = (
            0.0
            if elapsed == dt
            else _account_transition(a, r, w, dt, reject_underflow=stop_at_depletion)
        )
        current_time = next_time
        if stop_at_depletion and a < 0:
            return {
                "status": "depleted",
                "event_time": current_time,
                "final_time": current_time,
                "final_balance": 0.0,
            }
        a = finite(a + jump, "post-jump balance")
        if stop_at_depletion and a <= 0:
            return {
                "status": "depleted",
                "event_time": current_time,
                "final_time": current_time,
                "final_balance": 0.0,
            }
    return {
        "status": "completed",
        "event_time": None,
        "final_time": T,
        "final_balance": a,
    }


def assessment() -> Assessment:
    return {
        "linear_estimate": linear_crossing(
            12, 13, account(1000, 0.04, 100, 12), account(1000, 0.04, 100, 13)
        ),
        "threshold_times": {
            str(w): depletion_time(1000, 0.04, w) for w in (39, 40, 41)
        },
        "policy_examples": {
            "stop": simulate_jumps(100, 0, 50, 3, []),
            "signed": simulate_jumps(100, 0, 50, 3, [], False),
            "deposit_at_zero": simulate_jumps(100, 0, 50, 3, [(2, 100)]),
        },
        "depletion_positive_rate": depletion_time(1000, 0.04, 100),
        "depletion_zero_rate": depletion_time(1000, 0, 100),
        "depletion_negative_rate": depletion_time(1000, -0.02, 50),
        "no_depletion": depletion_time(1000, 0.04, 40),
        "jump_balance": simulate_jumps(1000, 0.05, 0, 5, [(2, 200)]),
        "terminal_depletion": simulate_jumps(1000, 0.04, 100, 20, []),
        "runtime_certified": False,
        "independent_review_completed": False,
    }


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
