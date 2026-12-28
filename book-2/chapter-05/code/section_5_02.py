"""Section 5.2: arithmetic and geometric sequences and finite sums."""
import math

from decimal import Context, Decimal, Overflow, localcontext
from fractions import Fraction

from section_5_01 import finite as finite


def count(value: object) -> int:
    if type(value) is not int:
        raise TypeError("term count or index must be an integer")
    if value < 0:
        raise ValueError("term count or index must be nonnegative")
    return value


def _rounded(amount: Fraction | Decimal) -> float:
    value = float(amount)
    if not math.isfinite(value) or (value == 0 and amount != 0):
        raise OverflowError("sequence result outside usable float range")
    return value


def arithmetic_term(first: object, difference: object, index: object) -> float:
    a = Fraction(finite(first, "first"))
    d = Fraction(finite(difference, "difference"))
    return _rounded(a + count(index) * d)


def arithmetic_sum(first: object, difference: object, terms: object) -> float:
    a = Fraction(finite(first, "first"))
    d = Fraction(finite(difference, "difference"))
    n = count(terms)
    return _rounded(n * (2*a + (n-1)*d) / 2)


def _power(q: Decimal, n: int) -> Decimal:
    try:
        return q**n
    except Overflow as exc:
        raise OverflowError("geometric power outside working range") from exc


def geometric_term(first: object, ratio: object, index: object) -> float:
    a = finite(first, "first")
    q = finite(ratio, "ratio")
    n = count(index)
    if n == 0 or a == 0:
        return a
    if q == 0:
        return 0.0
    with localcontext(Context(prec=400)):
        value = Decimal.from_float(a) * _power(Decimal.from_float(q), n)
        if not value:
            raise OverflowError("geometric term underflow")
        return _rounded(value)


def _sum(a: float, q: Decimal, n: int) -> float:
    if n == 0 or a == 0:
        return 0.0
    if n == 1 or q == 0:
        return a
    if q == 1:
        return _rounded(Fraction(a) * n)
    # Divide before scaling by a. Keep the original rate near one.
    delta = q - 1
    if abs(delta) < Decimal("0.5") and n <= 2**53:
        i = float(delta)
        exponent = n * math.log1p(i)
        if abs(exponent) <= 100:
            return _rounded(Decimal.from_float(a) * Decimal.from_float(math.expm1(exponent) / i))
    # Signed ratios and large powers need a wider intermediate range.
    return _rounded(Decimal.from_float(a) * (_power(q, n) - 1) / delta)


def geometric_sum(first: object, ratio: object, terms: object) -> float:
    a = finite(first, "first")
    q = finite(ratio, "ratio")
    with localcontext(Context(prec=400)):
        return _sum(a, Decimal.from_float(q), count(terms))


def future_value_end_deposits(deposit: object, periodic_rate: object, periods: object) -> float:
    c = finite(deposit, "deposit")
    i = finite(periodic_rate, "periodic_rate")
    n = count(periods)
    if i <= -1:
        raise ValueError("periodic accumulation factor must be positive")
    with localcontext(Context(prec=400)):
        return _sum(c, 1 + Decimal.from_float(i), n)


if __name__ == "__main__":
    print("Arithmetic sequence:", [arithmetic_term(100, 10, n) for n in range(4)])
    print("Arithmetic sum:", arithmetic_sum(100, 10, 4))
    print("Geometric sequence:", [geometric_term(1000, 1.05, n) for n in range(4)])
    print("Three end-period deposits:", future_value_end_deposits(100, 0.10, 3))
