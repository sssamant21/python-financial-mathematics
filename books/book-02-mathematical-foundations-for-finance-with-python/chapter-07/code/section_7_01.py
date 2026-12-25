"""Section 7.1: limits, removable holes, and stable zero-rate factors."""
import math
from collections.abc import Iterable
from decimal import Context, Decimal, Overflow, localcontext


def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} is outside finite float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def removable(x: float) -> float:
    """(x*x - 4)/(x-2), evaluated by its simplified form for x != 2."""
    x = finite(x, "x")
    if x == 2:
        raise ValueError("original rational function is undefined at x=2")
    return x + 2

def modified(x: float) -> float:
    """Function value 100 at x=2; nearby values approach 4."""
    x = finite(x, "x")
    return 100.0 if x == 2 else x + 2

def approach_table(center: float, steps: Iterable[float] = (0.1, 0.01, 0.001)
                   ) -> list[tuple[float, float, float, float]]:
    a = finite(center, "center")
    rows = []
    for step in steps:
        h = finite(step, "step")
        if h <= 0:
            raise ValueError("steps must be positive")
        left, right = a-h, a+h
        if left == a or right == a:
            raise ValueError("step too small to represent a distinct float")
        rows.append((left, removable(left), right, removable(right)))
    return rows

def _validate(rate: float, periods: int) -> float:
    r = finite(rate, "rate")
    if r <= -1:
        raise ValueError("effective rate must exceed -1")
    if type(periods) is not int:
        raise TypeError("periods must be an integer")
    if periods < 0:
        raise ValueError("periods must be nonnegative")
    return r


def annuity_factor(rate: float, periods: int) -> float:
    r = _validate(rate, periods)
    if periods <= 1 or r == 0:
        return float(periods)
    x = math.log1p(r)
    try:
        result = math.expm1(periods * x) / r
    except OverflowError:
        # Recompute before rounding when an intermediate exceeds float range.
        with localcontext(Context(prec=400)):
            d = Decimal(r)
            try:
                result = float(((1+d)**periods - 1) / d)
            except Overflow as exc:
                raise OverflowError("annuity factor overflow") from exc
    if not math.isfinite(result):
        raise OverflowError("annuity factor overflow")
    return result


def direct_factor(rate: float, periods: int) -> float:
    """Accumulate one unit at each period end without a geometric quotient."""
    r = _validate(rate, periods)
    with localcontext(Context(prec=60)):
        balance = Decimal(0)
        growth = 1 + Decimal(r)
        bound = Decimal("1e309")
        for _ in range(periods):
            balance = balance * growth + 1
            if balance > bound:
                raise OverflowError("annuity factor overflow")
        result = float(balance)
    if not math.isfinite(result):
        raise OverflowError("annuity factor overflow")
    return result


if __name__ == "__main__":
    for left, fl, right, fr in approach_table(2):
        print(f"left {left:.6f}: {fl:.6f} | right {right:.6f}: {fr:.6f}")
    print("Modified function at x=2:", modified(2))
    for r in (0.05, 1e-4, 1e-8, 0):
        print(f"r={r:.8g}, A_5={annuity_factor(r, 5):.12f}")
