"""Floating-point comparison examples; educational draft."""

import math
from numbers import Real
from fractions import Fraction


def _finite(x: object, name: str) -> Fraction:
    if isinstance(x, bool) or not isinstance(x, Real):
        raise TypeError(f"{name} must be real and not bool")
    try:
        value = float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} is outside float range") from exc
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    if value == 0 and x != 0:
        raise ValueError(f"{name} underflows during float conversion")
    return Fraction.from_float(value)


def errors(actual: object, reference: object) -> tuple[float, float | None]:
    """Round each reported magnitude once, independently."""
    a, b = _finite(actual, "actual"), _finite(reference, "reference")
    gap = abs(a - b)
    try:
        absolute = float(gap)
    except OverflowError as exc:
        raise OverflowError("absolute error exceeds float range") from exc
    if b == 0:
        return absolute, None
    try:
        return absolute, float(gap / abs(b))
    except OverflowError as exc:
        raise OverflowError("relative error exceeds float range") from exc


def close_to_reference(
    actual: object, reference: object, *, atol: object, rtol: object
) -> bool:
    """Asymmetric sum rule on the exact values of the converted floats."""
    a, b = _finite(actual, "actual"), _finite(reference, "reference")
    fixed, proportional = _finite(atol, "atol"), _finite(rtol, "rtol")
    if fixed < 0 or proportional < 0:
        raise ValueError("tolerances must be nonnegative")
    return abs(a - b) <= fixed + proportional * abs(b)


if __name__ == "__main__":
    print("0.1 + 0.2:", 0.1 + 0.2)
    print("Close:", close_to_reference(0.1 + 0.2, 0.3, atol=1e-15, rtol=1e-12))
    print("Errors:", errors(101, 100))
    x = 1e-12
    print("Direct and stable:", math.exp(x) - 1, math.expm1(x))
