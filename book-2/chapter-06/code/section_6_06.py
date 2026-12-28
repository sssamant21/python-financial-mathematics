"""Section 6.6: perpetuities, deferral, and exact tails."""
import math
from decimal import Context, Decimal, Overflow, localcontext
from fractions import Fraction

from section_6_02 import finite as finite, periods as periods
from section_6_03 import perpetuity, perpetuity_tail
from section_6_05 import growing_perpetuity as growing_perpetuity

level_perpetuity = perpetuity
level_tail = perpetuity_tail



def _rounded(value: Fraction | Decimal) -> float:
    result = float(value)
    if not math.isfinite(result) or (result == 0 and value != 0):
        raise OverflowError("result outside usable float range")
    return result


def _inputs(payment: float, growth: float, rate: float) -> tuple[Fraction, Fraction, Fraction]:
    c = Fraction(finite(payment, "payment"))
    g = Fraction(finite(growth, "growth"))
    r = Fraction(finite(rate, "rate"))
    if g <= -1 or r <= -1:
        raise ValueError("growth factors must be positive")
    return c, g, r


def _remaining(payment: float, growth: float, rate: float, n: int,
               grow_before_start: bool) -> float:
    c, g, r = _inputs(payment, growth, rate)
    periods(n)
    if not c:
        return 0.0
    if r <= g:
        raise ValueError("nonzero perpetuity requires rate > growth")
    # A deferred stream specifies the first actual payment. A tail uses C1.
    ratio = (1 + g if grow_before_start else 1) / (1 + r)
    base = c / (r - g)
    bits = max(ratio.numerator.bit_length(), ratio.denominator.bit_length())
    if bits * n <= 100_000:
        return _rounded(base * ratio**n)
    with localcontext(Context(prec=450)):
        scale = Decimal(base.numerator) / Decimal(base.denominator)
        factor = Decimal(ratio.numerator) / Decimal(ratio.denominator)
        try:
            result = scale * factor**n
        except Overflow as exc:
            raise OverflowError("deferred value exceeds working range") from exc
        if not result:
            raise OverflowError("nonzero tail below working range")
        return _rounded(result)


def deferred_level(payment: float, rate: float, deferred_periods: int) -> float:
    return level_tail(payment, rate, deferred_periods)


def deferred_growing(first_payment_after_deferral: float, growth: float,
                     rate: float, deferred_periods: int) -> float:
    return _remaining(first_payment_after_deferral, growth, rate, deferred_periods, False)


def growing_tail(first_payment: float, growth: float, rate: float,
                 completed_periods: int) -> float:
    return _remaining(first_payment, growth, rate, completed_periods, True)


def finite_level_pv(payment: float, rate: float, n: int) -> float:
    return finite_growing_pv(payment, 0, rate, n)


def finite_growing_pv(first_payment: float, growth: float, rate: float, n: int) -> float:
    """Direct discounted-term accumulation for short verification schedules."""
    c, g, r = _inputs(first_payment, growth, rate)
    periods(n)
    if not n or not c:
        return 0.0
    term = c / (1 + r)
    ratio = (1 + g) / (1 + r)
    if ratio == 1:
        return _rounded(n * term)
    total = Fraction(0)
    for _ in range(n):
        total += term
        term *= ratio
    return _rounded(total)


if __name__ == "__main__":
    print("Level perpetuity:", level_perpetuity(100, 0.05))
    print("Deferred by 3:", deferred_level(100, 0.05, 3))
    print("Level tail after 10:", level_tail(100, 0.05, 10))
    print("Growing perpetuity:", growing_perpetuity(100, 0.02, 0.05))
    print("Growing tail after 5:", growing_tail(100, 0.02, 0.05, 5))
