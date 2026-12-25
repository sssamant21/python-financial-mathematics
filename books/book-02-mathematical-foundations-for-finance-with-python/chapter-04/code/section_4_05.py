"""Section 4.5 — Solving for time and growth rate.

Educational floating-point implementation; no settlement-grade rounding.
"""
import math

from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext

import section_4_02 as growth
import section_4_03 as logs
from section_4_04 import positive_frequency, periods_count


def real(value: object, name: str) -> float:
    return growth.finite(value, name)


def positive(value: object, name: str) -> float:
    return logs.finite_positive(value, name)


def log_ratio(initial: object, final: object) -> float:
    return logs.log_return(initial, final)


def periods_to_target(initial: object, target: object, periodic_rate: object) -> float:
    step = growth.continuous_rate_from_effective(periodic_rate)
    return growth.time_to_target(initial, target, step)


def periodic_rate_from_values(initial: object, final: object, periods: object) -> float:
    return growth.effective_rate(growth.continuous_rate(initial, final, periods))


def nominal_rate_from_values(initial: object, final: object,
                             periods: object, frequency: object) -> float:
    m = positive_frequency(frequency)
    n = periods_count(periods)
    result = m * periodic_rate_from_values(initial, final, n)
    if not math.isfinite(result) or result <= -m:
        raise OverflowError("nominal rate outside the usable range")
    return result


def continuous_time_to_target(initial: object, target: object, rate: object) -> float:
    return growth.time_to_target(initial, target, rate)


def continuous_rate_from_values(initial: object, final: object, years: object) -> float:
    return growth.continuous_rate(initial, final, years)


def _reached(start: Decimal, goal: Decimal, rate: Decimal, n: int) -> bool:
    """Bound the balance by rounding each positive multiplication outward."""
    for rounding in (ROUND_FLOOR, ROUND_CEILING):
        with localcontext(Context(prec=400, rounding=rounding)):
            balance, factor, k = start, 1 + rate, n
            while k:
                if k % 2:
                    balance *= factor
                k //= 2
                if k:
                    factor *= factor
            if rounding == ROUND_FLOOR and balance >= goal:
                return True
            if rounding == ROUND_CEILING and balance < goal:
                return False
    raise ArithmeticError("threshold unresolved at 400 decimal digits")


def first_period_at_least(initial: object, target: object, periodic_rate: object) -> int:
    """Use integer inputs and the displayed decimal spellings of floats."""
    a = positive(initial, "initial")
    b = positive(target, "target")
    i = positive(periodic_rate, "periodic_rate")
    start, goal, rate = (Decimal(str(x)) for x in (initial, target, periodic_rate))
    if goal < start:
        raise ValueError("target must be at least initial")
    if goal == start:
        return 0
    limit = 10**12
    estimate = log_ratio(a, b) / math.log1p(i)
    high = max(1, math.ceil(min(estimate, limit)))
    low = 0
    if not _reached(start, goal, rate, high):
        low = high
        while high < limit:
            high = min(2 * high, limit)
            if _reached(start, goal, rate, high):
                break
            low = high
        else:
            raise ValueError("threshold beyond supported period count")
    # Maintain balance(low) < goal <= balance(high).
    while high - low > 1:
        mid = (low + high) // 2
        if _reached(start, goal, rate, mid):
            high = mid
        else:
            low = mid
    return high


if __name__ == "__main__":
    print("Doubling time at 5%:", periods_to_target(1000, 2000, 0.05))
    print("First completed period:", first_period_at_least(1000, 2000, 0.05))
    print("Continuous rate over 5 years:", continuous_rate_from_values(100, 150, 5))
