"""Section 5.1: sequence indexing, time grids, and cash-flow timing."""
import math
from collections.abc import Iterable, Mapping, Set
from decimal import Context, Decimal, localcontext


def finite(value: object, name: str) -> float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        number = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} is outside finite float range") from exc
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite")
    return number


def count(value: object) -> int:
    if type(value) is not int:
        raise TypeError("period count must be an integer")
    if value < 0:
        raise ValueError("period count must be nonnegative")
    return value


def time_grid(periods: object, years_per_period: object) -> list[float]:
    n = count(periods)
    step = finite(years_per_period, "years_per_period")
    if step <= 0:
        raise ValueError("years_per_period must be positive")
    if n > 2**53 or not math.isfinite(n * step):
        raise OverflowError("grid exceeds finite float range")
    grid = [k * step for k in range(n + 1)]
    if any(grid[k] <= grid[k - 1] for k in range(1, n + 1)):
        raise OverflowError("grid points must be distinct")
    return grid


def _schedule(payments: Iterable[object]) -> tuple[float, ...]:
    if isinstance(payments, (Mapping, Set, str, bytes, bytearray, memoryview)):
        raise TypeError("supply a finite ordered sequence of payment amounts")
    return tuple(finite(x, f"payment[{n}]") for n, x in enumerate(payments, 1))


def payment_for_period(payments: Iterable[object], period: object) -> float:
    if type(period) is not int or period < 1:
        raise ValueError("payment period must be a positive integer")
    values = _schedule(payments)
    if period > len(values):
        raise IndexError("payment period exceeds schedule")
    return values[period - 1]


def _factor(periodic_rate: object) -> Decimal:
    rate = finite(periodic_rate, "periodic_rate")
    if rate <= -1:
        raise ValueError("periodic accumulation factor must be positive")
    return 1 + Decimal.from_float(rate)


def _amount(value: Decimal) -> float:
    result = float(value)
    if not math.isfinite(result) or (result == 0 and value != 0):
        raise OverflowError("amount outside usable float range")
    return result


def balance_path(initial: object, periodic_rate: object, payments: Iterable[object],
                 timing: str = "end") -> list[float]:
    opening = finite(initial, "initial")
    if timing not in ("end", "begin"):
        raise ValueError("timing must be 'end' or 'begin'")
    with localcontext(Context(prec=400)):
        factor = _factor(periodic_rate)
        balance = Decimal.from_float(opening)
        balances = [opening]
        for payment in _schedule(payments):
            flow = Decimal.from_float(payment)
            if timing == "end":
                balance = balance * factor + flow
            else:
                balance = (balance + flow) * factor
            balances.append(_amount(balance))
    return balances


def present_value_end_payments(payments: Iterable[object], periodic_rate: object) -> float:
    """Discount backward one interval at a time, including the first."""
    with localcontext(Context(prec=400)):
        factor = _factor(periodic_rate)
        value = Decimal(0)
        for payment in reversed(_schedule(payments)):
            value = (value + Decimal.from_float(payment)) / factor
        return _amount(value)


if __name__ == "__main__":
    print("Monthly time grid:", time_grid(12, 1/12))
    print("End-of-period balances:", balance_path(1000, 0.01, (100, 100)))
    print("Beginning-of-period balances:",
          balance_path(1000, 0.01, (100, 100), timing="begin"))
