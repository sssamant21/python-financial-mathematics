"""Section 4.8: conditioning, sensitivity, and model limitations."""
import math

from collections.abc import Callable
from fractions import Fraction

import section_4_02 as growth
from section_4_02 import finite as finite
from section_4_03 import finite_positive


def positive(value: object, name: str) -> float:
    return finite_positive(value, name)


def _rounded(value: Fraction) -> float:
    result = float(value)
    if result == 0 and value:
        raise OverflowError("sensitivity underflow")
    return result


def continuous_future_value(principal: object, rate: object, years: object) -> float:
    return growth.continuous_value(positive(principal, "principal"), rate, years)


def relative_fv_sensitivity_to_rate(years: object) -> float:
    t = finite(years, "years")
    if t < 0:
        raise ValueError("years must be nonnegative")
    return t


def periodic_relative_fv_sensitivity(periodic_rate: object, periods: object) -> float:
    rate = finite(periodic_rate, "periodic_rate")
    if rate <= -1:
        raise ValueError("periodic factor must be positive")
    if type(periods) is not int or periods < 0:
        raise ValueError("periods must be a nonnegative integer")
    return _rounded(Fraction(periods) / (1 + Fraction(rate)))


def implied_continuous_rate(initial: object, final: object, years: object) -> float:
    return growth.continuous_rate(initial, final, years)


def implied_rate_sensitivity_to_final(final: object, years: object) -> float:
    f = positive(final, "final")
    t = positive(years, "years")
    return _rounded(1 / (Fraction(t) * Fraction(f)))


def implied_time(initial: object, final: object, rate: object) -> float:
    return growth.time_to_target(initial, final, rate)


def time_sensitivity_to_rate(initial: object, final: object, rate: object) -> float:
    r = finite(rate, "rate")
    t = implied_time(initial, final, r)
    return _rounded(-Fraction(t) / Fraction(r))


def central_difference(function: Callable[[float], float], x: object, step: object) -> float:
    center = finite(x, "x")
    h = positive(step, "step")
    left, right = center - h, center + h
    if not math.isfinite(left) or not math.isfinite(right):
        raise OverflowError("perturbed input outside float range")
    if left == center or right == center:
        raise ValueError("step too small to perturb x")
    high = finite(function(right), "upper sample")
    low = finite(function(left), "lower sample")
    # Use the actual sample spacing. Neither difference has to fit in a float.
    return _rounded((Fraction(high) - Fraction(low)) / (Fraction(right) - Fraction(left)))


if __name__ == "__main__":
    print("Rate sensitivity over 30 years:",
          relative_fv_sensitivity_to_rate(30))
    print("Implied continuous rate:",
          implied_continuous_rate(100, 150, 5))
    print("Time sensitivity:",
          time_sensitivity_to_rate(100, 150, 0.08))
