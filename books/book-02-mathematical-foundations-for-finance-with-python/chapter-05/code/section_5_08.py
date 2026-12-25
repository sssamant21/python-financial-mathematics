"""Section 5.8: withdrawal feasibility and depletion boundaries."""
import math
from collections.abc import Iterable
from fractions import Fraction
from typing import TypedDict


class Result(TypedDict):
    closing_balance: float
    first_infeasible: int | None
    ledger: list[dict[str, float]]


def number(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} is outside finite range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x


def _amount(value: float, name: str) -> Fraction:
    number(value, name)
    return Fraction(value)


def _display(value: Fraction) -> float:
    result = float(value)
    if result == 0 and value:
        raise OverflowError("nonzero amount below display range")
    return result


def simulate_withdrawals(initial: float, rates: Iterable[float],
                         withdrawals: Iterable[float], timing: str = "end",
                         policy: str = "reject") -> Result:
    """Stop at the payment instant on failure. Display amounts are rounded."""
    b = _amount(initial, "initial")
    if b < 0:
        raise ValueError("initial balance must be nonnegative")
    if timing not in ("end", "begin"):
        raise ValueError("timing must be 'end' or 'begin'")
    if policy not in ("reject", "partial"):
        raise ValueError("policy must be 'reject' or 'partial'")
    returns = tuple(_amount(x, "rate") for x in rates)
    requests = tuple(_amount(x, "withdrawal") for x in withdrawals)
    if len(returns) != len(requests):
        raise ValueError("schedule lengths differ")
    if any(x <= -1 for x in returns):
        raise ValueError("growth factors must be positive")
    if any(x < 0 for x in requests):
        raise ValueError("withdrawals must be nonnegative")
    rows: list[dict[str, float]] = []
    first_infeasible = None
    for n, (rate, requested) in enumerate(zip(returns, requests), 1):
        opening = b
        available = opening * (1 + rate) if timing == "end" else opening
        feasible = requested <= available
        paid = requested if feasible else (Fraction(0) if policy == "reject" else available)
        b = available - paid
        if feasible and timing == "begin":
            b *= 1 + rate
        rows.append({"period": n, "opening": _display(opening), "rate": float(rate),
                     "requested": _display(requested), "available": _display(available),
                     "paid": _display(paid), "feasible": feasible, "closing": _display(b)})
        if not feasible:
            first_infeasible = n
            break
    return {"closing_balance": _display(b), "first_infeasible": first_infeasible,
            "ledger": rows}


def zero_rate_first_infeasible(initial: float, withdrawal: float) -> int:
    b = _amount(initial, "initial")
    w = _amount(withdrawal, "withdrawal")
    if b < 0 or w <= 0:
        raise ValueError("require nonnegative initial and positive withdrawal")
    return b // w + 1


if __name__ == "__main__":
    result = simulate_withdrawals(500, (0.01,)*3, (200,)*3)
    print("First infeasible period:", result["first_infeasible"])
    print("Ledger:", result["ledger"])
