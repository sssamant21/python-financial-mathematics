"""Metamorphic checks with bounded, synthetic cash flows; educational draft."""

import math
from collections.abc import Iterable, Iterator
from _valuation_math import scaled_exponential
import random
from fractions import Fraction
from numbers import Real


def finite(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be real, excluding bool")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    if result == 0 and value != 0:
        raise ValueError(f"{name} underflows during float conversion")
    return result


def pv(amount: object, rate: object, years: object) -> float:
    """Continuous discounting for finite inputs and nonnegative time."""
    amount, rate, years = (
        finite(x, name)
        for x, name in ((amount, "amount"), (rate, "rate"), (years, "years"))
    )
    if years < 0:
        raise ValueError("years must be nonnegative")
    exponent = -rate * years
    if not math.isfinite(exponent):
        raise OverflowError("discount exponent exceeds float range")
    # Preserve the exponent guard but scale before rounding the final PV.
    try:
        return scaled_exponential(
            amount, -Fraction(rate) * Fraction(years), allow_underflow=True
        )
    except ValueError as exc:
        raise OverflowError("present value exceeds float range") from exc


def portfolio(flows: Iterable[tuple[object, object]], rate: object) -> float:
    """flows is a sequence of (amount, years) pairs."""
    rate = finite(rate, "rate")
    total = sum(
        (Fraction(pv(amount, rate, years)) for amount, years in flows), Fraction(0)
    )
    try:
        return float(total)
    except OverflowError as exc:
        raise OverflowError("portfolio value exceeds float range") from exc


def close(a: float, b: float) -> bool:
    if not (math.isfinite(a) and math.isfinite(b)):
        return False
    return math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-9)


def cases(
    seed: int = 2006, count: int = 20
) -> Iterator[tuple[float, float, float, float]]:
    if type(seed) is not int or type(count) is not int:
        raise TypeError("seed and count must be integers, excluding bool")
    if count <= 0:
        raise ValueError("count must be positive")
    rng = random.Random(seed)
    for _ in range(count):
        yield (
            rng.uniform(-1000, 1000),
            rng.uniform(-0.05, 0.15),
            rng.uniform(0, 10),
            rng.uniform(-3, 3),
        )


def demonstrate() -> None:
    for amount, rate, years, factor in cases():
        source = pv(amount, rate, years)
        actual = pv(factor * amount, rate, years)
        expected = factor * source
        if not close(actual, expected):
            raise AssertionError((amount, rate, years, factor, actual, expected))
    flows = [(100, 1), (200, 2)]
    if not close(portfolio(flows, 0.05), portfolio(reversed(flows), 0.05)):
        raise AssertionError("pair permutation changed the valuation")
    if portfolio(flows, 0) != 300:
        raise AssertionError("zero-rate benchmark failed")
    print(
        "PASS seed=2006 count=20 rel_tol=1e-12 abs_tol=1e-9 plus permutation and zero-rate benchmark"
    )


if __name__ == "__main__":
    demonstrate()
