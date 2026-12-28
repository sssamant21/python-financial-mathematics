"""Section 6.3: infinite geometric series and discounted cash flows."""
import math
from decimal import Context, Decimal, localcontext
from fractions import Fraction

from section_6_02 import finite as finite, geometric_sum


def nonnegative_int(value: int, name: str) -> int:
    if type(value) is not int:
        raise TypeError(f"{name} must be an integer")
    if value < 0:
        raise ValueError(f"{name} must be nonnegative")
    return value


def _rounded(value: Fraction | Decimal) -> float:
    result = float(value)
    if not math.isfinite(result) or (result == 0 and value != 0):
        raise OverflowError("result outside usable float range")
    return result


def _scaled_power(amount: Fraction, q: Fraction, n: int) -> float:
    """Scale before converting to float. The nonzero series have |q| < 1."""
    if n == 0 or not amount:
        return _rounded(amount)
    if not q:
        return 0.0
    if n * q.denominator.bit_length() <= 100_000:
        return _rounded(amount * q**n)
    # Keep enough digits to distinguish discount factors near one.
    with localcontext(Context(prec=450)):
        ratio = Decimal(abs(q.numerator)) / Decimal(q.denominator)
        scale = Decimal(amount.numerator) / Decimal(amount.denominator)
        value = scale * ratio**n
        if not value:
            raise OverflowError("nonzero tail below float range")
        return _rounded(-value if q < 0 and n % 2 else value)


def geometric_partial(ratio: float, terms: int) -> float:
    """Unit first term. Finite sums need no convergence test."""
    return geometric_sum(ratio, nonnegative_int(terms, "terms"))


def geometric_infinite(ratio: float, first: float = 1) -> float:
    """The infinite sum is the whole tail at index zero."""
    return geometric_remainder(ratio, 0, first)


def geometric_remainder(ratio: float, terms: int, first: float = 1) -> float:
    """Signed remainder after summing the specified number of terms."""
    q = Fraction(finite(ratio, "ratio"))
    n = nonnegative_int(terms, "terms")
    a = Fraction(finite(first, "first"))
    if not a:
        return 0.0
    if abs(q) >= 1:
        raise ValueError("nonzero geometric series requires |ratio| < 1")
    return _scaled_power(a / (1 - q), q, n)


def _inputs(payment: float, rate: float) -> tuple[Fraction, Fraction]:
    c = Fraction(finite(payment, "payment"))
    r = Fraction(finite(rate, "rate"))
    if r <= 0:
        raise ValueError("positive discount rate required")
    return c, r


def perpetuity(payment: float, rate: float, timing: str = "end") -> float:
    """Present value with first payment at time one or zero."""
    c, r = _inputs(payment, rate)
    if timing not in ("end", "begin"):
        raise ValueError("timing must be end or begin")
    return _rounded(c / r + (c if timing == "begin" else 0))


def perpetuity_tail(payment: float, rate: float, completed_periods: int) -> float:
    """Time-zero value of payments from completed_periods + 1 onward."""
    c, r = _inputs(payment, rate)
    n = nonnegative_int(completed_periods, "completed_periods")
    return _scaled_power(c / r, 1 / (1 + r), n)


if __name__ == "__main__":
    print("Infinite sum at q=0.8:", geometric_infinite(0.8))
    print("First four terms:", geometric_partial(0.8, 4))
    print("Remainder:", geometric_remainder(0.8, 4))
    print("Ordinary perpetuity:", perpetuity(100, 0.05))
    print("Due perpetuity:", perpetuity(100, 0.05, "begin"))
    print("Tail after ten payments:", perpetuity_tail(100, 0.05, 10))
