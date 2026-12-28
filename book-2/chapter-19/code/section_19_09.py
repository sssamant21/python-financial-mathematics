"""Book 02 Section 19.9: continuous account and depletion simulator."""

import json
from collections.abc import Sequence
from typing import TypedDict
from fractions import Fraction
from section_19_08 import (
    finite as finite,
    depletion_time as _withdrawal_depletion,
    continuous_contributions as _continuous_transition,
    _continuous_balance,
    _depletion_elapsed,
)


class Inputs(TypedDict):
    initial: float
    rate: float
    flow: float
    horizon: float
    jumps: tuple[tuple[float, float], ...]


Event = dict[str, str | float]


class Report(TypedDict):
    inputs: Inputs
    model: str
    event_policy: dict[str, str]
    status: str
    final_time: float
    final_balance: float
    depletion_time: float | None
    depletion_rounded_to_start: bool
    scheduled_jumps: int
    applied_jumps: int
    events: list[Event]
    units: dict[str, str]
    runtime_certified: bool
    independent_review_completed: bool


class Assessment(TypedDict):
    growth: Report
    contributions: Report
    depletion: Report
    scheduled_deposit: Report
    late_deposit: Report
    monthly_deposits: Report
    monthly_stream: Report
    withdrawal_times: dict[str, float | None]
    deposit_by_year: dict[str, float]
    runtime_certified: bool
    independent_review_completed: bool


def transition(balance: float, rate: float, flow: float, years: float) -> float:
    a, r, u, t = (
        finite(v, n)
        for v, n in (
            (balance, "balance"),
            (rate, "rate"),
            (flow, "flow"),
            (years, "years"),
        )
    )
    if t < 0:
        raise ValueError("years must be nonnegative")
    return _continuous_transition(a, r, u, t)


def depletion_time(balance: float, rate: float, flow: float) -> float | None:
    a, r, u = finite(balance, "balance"), finite(rate, "rate"), finite(flow, "flow")
    if a < 0:
        raise ValueError("balance must be nonnegative")
    if a == 0:
        return 0.0
    if u >= 0:
        return None
    return _withdrawal_depletion(a, r, -u)


def simulate(
    initial: float,
    rate: float,
    flow: float,
    horizon: float,
    jumps: Sequence[Sequence[float]] = (),
) -> Report:
    a, r, u, T = (
        finite(v, n)
        for v, n in (
            (initial, "initial"),
            (rate, "rate"),
            (flow, "flow"),
            (horizon, "horizon"),
        )
    )
    if a < 0 or T < 0:
        raise ValueError("initial and horizon must be nonnegative")
    if not isinstance(jumps, (list, tuple)):
        raise TypeError("jumps must be a sequence")
    scheduled: list[tuple[float, float]] = []
    previous = -1.0
    for event in jumps:
        if not isinstance(event, (tuple, list)) or len(event) != 2:
            raise ValueError("each jump must be (time, amount)")
        t, j = finite(event[0], "jump time"), finite(event[1], "jump amount")
        if t < 0 or t > T or t <= previous:
            raise ValueError("jump times must be unique, increasing, within horizon")
        scheduled.append((t, j))
        previous = t
    inputs: Inputs = {
        "initial": a,
        "rate": r,
        "flow": u,
        "horizon": T,
        "jumps": tuple(scheduled),
    }
    time = 0.0
    log: list[Event] = []
    applied = 0
    # Explicit policy: jumps at t=0 are applied before initial depletion.
    if scheduled and scheduled[0][0] == 0:
        j = scheduled.pop(0)[1]
        a = finite(a + j, "post-jump balance")
        applied += 1
        log.append({"type": "jump", "time": 0.0, "amount": j, "balance": a})
    if a <= 0:
        log.append({"type": "depletion", "time": 0.0})
        return _result("depleted", 0, 0, 0.0, len(jumps), applied, log, inputs)
    for event_time, jump, is_scheduled in [(t, j, True) for t, j in scheduled] + [
        (T, 0.0, False)
    ]:
        start = Fraction(time)
        dt = Fraction(event_time) - start
        crossing = _depletion_elapsed(a, r, -u, for_order=True) if u < 0 else None
        # Order before rounding the reported absolute timestamp.
        if crossing is not None and Fraction(crossing) <= dt:
            event_at = float(start + Fraction(crossing))
            log.append({"type": "depletion", "time": event_at})
            return _result(
                "depleted",
                event_at,
                0.0,
                event_at,
                len(jumps),
                applied,
                log,
                inputs,
                rounded_to_start=crossing > 0 and event_at == time,
            )
        rounded_dt = float(dt)
        a = (
            transition(a, r, u, rounded_dt)
            if Fraction(rounded_dt) == dt
            else _continuous_balance(a, r, u, dt)
        )
        time = event_time
        if a <= 0:
            log.append({"type": "depletion", "time": time})
            return _result(
                "depleted", time, 0.0, time, len(jumps), applied, log, inputs
            )
        if is_scheduled:
            a = finite(a + jump, "post-jump balance")
            applied += 1
            log.append({"type": "jump", "time": time, "amount": jump, "balance": a})
            if a <= 0:
                log.append({"type": "depletion", "time": time})
                return _result(
                    "depleted", time, 0.0, time, len(jumps), applied, log, inputs
                )
    return _result("completed", T, a, None, len(jumps), applied, log, inputs)


def _result(
    status: str,
    time: float,
    balance: float,
    event_time: float | None,
    scheduled: int,
    applied: int,
    events: list[Event],
    inputs: Inputs,
    *,
    rounded_to_start: bool = False
) -> Report:
    return {
        "inputs": inputs,
        "depletion_rounded_to_start": rounded_to_start,
        "model": "constant_rate_continuous_account",
        "event_policy": {
            "initial_jump": "before_initial_depletion",
            "coincident_future_jump": "depletion_first",
        },
        "status": status,
        "final_time": time,
        "final_balance": balance,
        "depletion_time": event_time,
        "scheduled_jumps": scheduled,
        "applied_jumps": applied,
        "events": events,
        "units": {
            "time": "years",
            "balance": "currency",
            "rate": "inverse_years",
            "flow": "currency_per_year",
        },
        "runtime_certified": False,
        "independent_review_completed": False,
    }


def assessment() -> Assessment:
    return {
        "growth": simulate(1000, 0.04, 0, 5),
        "contributions": simulate(1000, 0.04, 200, 5),
        "depletion": simulate(1000, 0.04, -100, 20),
        "scheduled_deposit": simulate(1000, 0.05, 0, 5, [(2, 200)]),
        "monthly_deposits": simulate(
            1000, 0.04, 0, 1, [(i / 12, 100) for i in range(1, 13)]
        ),
        "monthly_stream": simulate(1000, 0.04, 1200, 1),
        "withdrawal_times": {
            str(w): depletion_time(1000, 0.04, -w) for w in (39, 40, 41)
        },
        "deposit_by_year": {
            str(i): simulate(1000, 0.05, 0, 5, [(i, 200)])["final_balance"]
            for i in (1, 2, 3)
        },
        "late_deposit": simulate(100, 0, -50, 5, [(3, 1000)]),
        "runtime_certified": False,
        "independent_review_completed": False,
    }


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
