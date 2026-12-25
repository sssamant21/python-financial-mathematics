"""Section 6.8: zero rates and independent finite-series verification."""
from fractions import Fraction

from section_6_02 import finite as finite, periods as periods
from section_6_04 import annuity_value as annuity_value
from section_6_05 import growing_value as growing_value


def direct_value(first_payment: float, growth: float, rate: float, n: int,
                 kind: str = "pv", timing: str = "end") -> float:
    """Enumerate dated payments without a geometric quotient or logarithms."""
    cash = Fraction(finite(first_payment, "first_payment"))
    step = 1 + Fraction(finite(growth, "growth"))
    factor = 1 + Fraction(finite(rate, "rate"))
    periods(n)
    if step <= 0 or factor <= 0:
        raise ValueError("rates must exceed -1")
    if kind not in ("pv", "fv") or timing not in ("end", "begin"):
        raise ValueError("invalid valuation convention")
    if not n or not cash:
        return 0.0

    # Moving a payment one date later divides its weight by the same factor
    # for either valuation date. This reference is for short schedules.
    horizon = 0 if kind == "pv" else n
    first_date = 1 if timing == "end" else 0
    weight: Fraction = factor ** (horizon - first_date)
    total = Fraction(0)
    for _ in range(n):
        total += cash * weight
        cash *= step
        weight /= factor
    result = float(total)
    if not result and total:
        raise OverflowError("nonzero value below float range")
    return result


if __name__ == "__main__":
    print("Zero-rate annuity PV:", annuity_value(250, 0, 8))
    print("Zero-rate growing PV:", growing_value(100, 0.02, 0, 3))
    print("Independent growing PV:", direct_value(100, 0.02, 0, 3))
