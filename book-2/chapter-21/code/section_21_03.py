"""Educational cash-flow and rate functions; not production valuation."""

import math
from collections.abc import Iterable
from decimal import (
    Context,
    Decimal,
    localcontext,
    ROUND_HALF_EVEN,
    InvalidOperation,
    DivisionByZero,
    Overflow,
)
from fractions import Fraction
from numbers import Real


def _finite(x: object, name: str) -> float:
    if isinstance(x, bool) or not isinstance(x, Real):
        raise TypeError(f"{name} must be a real number, excluding bool")
    try:
        converted = float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} exceeds float range") from exc
    if not math.isfinite(converted):
        raise ValueError(f"{name} must be finite")
    if converted == 0 and x != 0:
        raise ValueError(f"{name} underflows during float conversion")
    return converted


def _rounded(value: Decimal | Fraction, name: str) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise OverflowError(f"{name} exceeds float range") from exc
    if not math.isfinite(result):
        raise OverflowError(f"{name} exceeds float range")
    return result


def _validated_rate(rate: object, convention: str) -> float:
    rate = _finite(rate, "rate")
    if convention == "effective_annual":
        if rate <= -1:
            raise ValueError("effective annual rate must exceed -1")
    elif convention != "continuous":
        raise ValueError("unsupported rate convention")
    return rate


def _exact_power(amount: float, rate: float, years: float, name: str) -> float | None:
    """Use rational powers when the root is exact and integers stay small."""
    gross = 1 + Fraction(rate)
    n, d = years.as_integer_ratio()
    # A binary64 horizon has a power-of-two denominator. Each exact
    # square root halves the exponent denominator without taking logs.
    while d > 1:
        a, b = math.isqrt(gross.numerator), math.isqrt(gross.denominator)
        if a * a != gross.numerator or b * b != gross.denominator:
            return None
        gross = Fraction(a, b)
        d //= 2
    if n * max(gross.numerator.bit_length(), gross.denominator.bit_length()) > 65536:
        return None
    return _rounded(Fraction(amount) / gross**n, name)


def _scaled_discount(
    amount: float, rate: float, years: float, convention: str, name: str
) -> float:
    if not amount or not years or not rate:
        return amount
    if convention == "effective_annual":
        exact = _exact_power(amount, rate, years, name)
        if exact is not None:
            return exact
    with localcontext(
        Context(
            prec=850,
            rounding=ROUND_HALF_EVEN,
            Emin=-999999,
            Emax=999999,
            capitals=1,
            clamp=0,
            flags=[],
            traps=[InvalidOperation, DivisionByZero, Overflow],
        )
    ):
        annual = Decimal(rate)
        if convention == "effective_annual":
            annual = (1 + annual).ln()
        exponent = -annual * Decimal(years)
        # At this scale even the smallest/largest nonzero binary64 amount
        # cannot recover a representable nonzero result on the other side.
        if exponent > 2000:
            raise OverflowError(f"{name} exceeds float range")
        if exponent < -2000:
            return math.copysign(0.0, amount)
        return _rounded(Decimal(amount) * exponent.exp(), name)


def discount_factor(rate: object, years: object, convention: str) -> float:
    rate, years = _finite(rate, "rate"), _finite(years, "years")
    if years < 0:
        raise ValueError("years must be nonnegative")
    _validated_rate(rate, convention)
    return _scaled_discount(1.0, rate, years, convention, "discount factor")


def to_continuous(effective_rate: object) -> float:
    rate = _finite(effective_rate, "effective rate")
    if rate <= -1:
        raise ValueError("effective annual rate must exceed -1")
    return math.log1p(rate)


def to_effective(continuous_rate: object) -> float:
    rate = _finite(continuous_rate, "continuous rate")
    try:
        result = math.expm1(rate)
    except OverflowError as exc:
        raise OverflowError("rate exceeds float range") from exc
    if not math.isfinite(result) or result <= -1:
        raise OverflowError("equivalent effective rate cannot be represented")
    return result


def present_value(
    flows: Iterable[Iterable[object]], rate: object, convention: str
) -> float:
    # Validate rate and convention even for an empty stream.
    rate = _validated_rate(rate, convention)
    pairs: list[tuple[float, float]] = []
    for amount, years in flows:
        amount = _finite(amount, "amount")
        years = _finite(years, "years")
        if years < 0:
            raise ValueError("years must be nonnegative")
        pairs.append((amount, years))
    # Preflight the whole stream before discounting any valid row.
    total = Fraction(0)
    for c, t in pairs:
        term = _scaled_discount(c, rate, t, convention, "cash-flow value")
        total += Fraction(term)
    return _rounded(total, "portfolio")


if __name__ == "__main__":
    print("Zero-rate value:", present_value([(100, 1), (200, 2)], 0, "continuous"))
    print("Equivalent continuous rate:", to_continuous(0.25))
