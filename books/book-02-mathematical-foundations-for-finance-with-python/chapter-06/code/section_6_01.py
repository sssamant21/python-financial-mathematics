"""Section 6.1: summation, products, and financial cash flows."""
import math
from collections.abc import Iterable
from fractions import Fraction


def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside finite range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x


def _exact(value: float, name: str) -> Fraction:
    finite(value, name)
    return Fraction(value)


def _rounded(amount: Fraction) -> float:
    result = float(amount)
    if result == 0 and amount:
        raise OverflowError("nonzero result below float range")
    return result


def _factor(rate: float) -> Fraction:
    q = 1 + _exact(rate, "rate")
    if q <= 0:
        raise ValueError("rates must be greater than -1")
    return q


def net_cash_flow(flows: Iterable[float]) -> float:
    return _rounded(sum((_exact(c, "cash_flow") for c in flows), Fraction(0)))


def accumulation_factor(rates: Iterable[float]) -> float:
    return _rounded(math.prod((_factor(r) for r in rates), start=Fraction(1)))


def future_value(initial: float, rates: Iterable[float], flows: Iterable[float]) -> float:
    """Build the weight of each end payment from later factors only."""
    start = _exact(initial, "initial")
    periods = list(zip(rates, flows, strict=True))
    total, weight = Fraction(0), Fraction(1)
    for rate, flow in reversed(periods):
        total += _exact(flow, "cash_flow") * weight
        weight *= _factor(rate)
    return _rounded(start * weight + total)


def iterative_value(initial: float, rates: Iterable[float], flows: Iterable[float]) -> float:
    """Apply the forward recurrence, one end payment at a time."""
    balance = _exact(initial, "initial")
    for rate, flow in zip(rates, flows, strict=True):
        balance = balance * _factor(rate) + _exact(flow, "cash_flow")
    return _rounded(balance)


if __name__ == "__main__":
    rates = (0.02, -0.01, 0.03)
    print("Net cash flow:", net_cash_flow((100, -40, 60)))
    print("Growth factor:", accumulation_factor(rates))
    print("No-flow final balance:", future_value(1000, rates, (0, 0, 0)))
    print("Variable-rate future value:",
          future_value(1000, rates, (100, -50, 0)))
