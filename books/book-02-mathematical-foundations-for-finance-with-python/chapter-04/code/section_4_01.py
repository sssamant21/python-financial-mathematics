"""Section 4.1: exact rational exponential growth and decay."""
from fractions import Fraction
from math import isqrt
from typing import Literal, TypedDict


class ExactRate(TypedDict):
    kind: Literal["exact"]
    rate: Fraction


class IrrationalRate(TypedDict):
    kind: Literal["not_rational"]
    ratio: Fraction
    periods: int


def rational(value: object) -> Fraction:
    if type(value) is not int and type(value) is not str and type(value) is not Fraction:
        raise TypeError("expected int, rational string, or Fraction")
    try:
        return Fraction(value)
    except ZeroDivisionError as exc:
        raise ValueError("a rational input must have a nonzero denominator") from exc


def nonnegative_integer(value: object, name: str) -> int:
    x = rational(value)
    if x < 0 or x.denominator != 1:
        raise ValueError(f"{name} must be a nonnegative integer")
    return int(x)


def _factor(rate: object, periods: object) -> Fraction:
    base = 1 + rational(rate)
    n = nonnegative_integer(periods, "periods")
    if base <= 0:
        raise ValueError("require rate > -1")
    return Fraction(base.numerator**n, base.denominator**n)


def future_value(initial: object, rate: object, periods: object) -> Fraction:
    start = rational(initial)
    if start < 0:
        raise ValueError("initial must be nonnegative")
    return start * _factor(rate, periods)


def cumulative_change(rate: object, periods: object) -> Fraction:
    """Signed change in the growth factor, expressed as a fraction of one."""
    return _factor(rate, periods) - 1


def linear_value(initial: object, increment: object, periods: object) -> Fraction:
    start, step = rational(initial), rational(increment)
    n = nonnegative_integer(periods, "periods")
    if start < 0:
        raise ValueError("initial must be nonnegative")
    return start + step*n


def _integer_nth_root(value: int, n: int) -> int | None:
    """Return an exact nonnegative root, or None if no integer root exists."""
    if value < 0 or n < 1:
        raise ValueError("require value >= 0 and n >= 1")
    if value in (0, 1) or n == 1:
        return value
    if n == 2:
        root = isqrt(value)
        return root if root*root == value else None
    bits = value.bit_length()
    if n >= bits:  # Even 2**n exceeds value.
        return None
    lo, hi = 1, 1 << ((bits + n - 1) // n)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**n <= value:
            lo = mid
        else:
            hi = mid
    return lo if lo**n == value else None


def implied_rate(initial: object, final: object, periods: object) -> ExactRate | IrrationalRate:
    """Recover the rate for a positive factor, classifying irrational roots."""
    start, end = rational(initial), rational(final)
    n = nonnegative_integer(periods, "periods")
    if start <= 0 or end <= 0 or n == 0:
        raise ValueError("require positive values and periods >= 1")
    ratio = end / start
    numerator = _integer_nth_root(ratio.numerator, n)
    denominator = _integer_nth_root(ratio.denominator, n)
    if numerator is None or denominator is None:
        return {"kind": "not_rational", "ratio": ratio, "periods": n}
    rate = Fraction(numerator, denominator) - 1
    if future_value(start, rate, n) != end:
        raise ArithmeticError("recovered rate failed forward substitution")
    return {"kind": "exact", "rate": rate}


if __name__ == "__main__":
    print("Growth:", future_value(1000, "1/20", 3))
    print("Decay:", future_value(500, "-1/5", 3))
    print("Implied rate:", implied_rate(100, 121, 2))
