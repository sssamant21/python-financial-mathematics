"""Section 4.4: periodic and continuous compounding.

Floating-point educational calculations; periodic time is a whole number of
completed compounding periods, not a fractional posting convention.
"""
import math

import section_4_02 as growth
from section_4_02 import finite as finite


def positive_frequency(value: object) -> int:
    if type(value) is not int:
        raise TypeError("frequency must be an integer")
    if value < 1:
        raise ValueError("frequency must be positive")
    if value > 2**53:
        raise ValueError("frequency exceeds exact integer range")
    return value


def periods_count(value: object) -> int:
    if type(value) is not int:
        raise TypeError("periods must be an integer")
    if value < 0:
        raise ValueError("periods must be nonnegative")
    if value > 2**53:
        raise ValueError("period count exceeds exact integer range")
    return value


def _log_period(nominal_rate: object, frequency: object) -> float:
    rate = finite(nominal_rate, "nominal_rate")
    m = positive_frequency(frequency)
    if rate <= -m:
        raise ValueError("periodic accumulation factor must be positive")
    if rate < -m / 2:
        # Add before dividing near the lower boundary to preserve the gap.
        return math.log((m + rate) / m)
    periodic = rate / m
    if periodic == 0 and rate != 0:
        raise OverflowError("periodic rate underflow")
    return math.log1p(periodic)


def periodic_factor(nominal_rate: object, frequency: object, periods: object) -> float:
    return periodic_future_value(1, nominal_rate, frequency, periods)


def periodic_future_value(principal: object, nominal_rate: object,
                          frequency: object, periods: object) -> float:
    return growth.continuous_value(principal, _log_period(nominal_rate, frequency),
                                   periods_count(periods))


def periodic_present_value(future: object, nominal_rate: object,
                           frequency: object, periods: object) -> float:
    return growth.continuous_present_value(future, _log_period(nominal_rate, frequency),
                                           periods_count(periods))


def effective_annual_rate(nominal_rate: object, frequency: object) -> float:
    return growth.effective_rate(continuous_from_nominal(nominal_rate, frequency))


def nominal_from_effective(effective_rate: object, frequency: object) -> float:
    m = positive_frequency(frequency)
    rate = continuous_from_effective(effective_rate)
    if m == 1:
        return finite(effective_rate, "effective_rate")
    result = m * math.expm1(rate / m)
    if result == 0 and rate != 0:
        raise OverflowError("nominal rate underflow")
    return result


def continuous_future_value(principal: object, continuous_rate: object, years: object) -> float:
    return growth.continuous_value(principal, continuous_rate, years)


def continuous_present_value(future: object, continuous_rate: object, years: object) -> float:
    return growth.continuous_present_value(future, continuous_rate, years)


def continuous_from_effective(effective_rate: object) -> float:
    return growth.continuous_rate_from_effective(effective_rate)


def effective_from_continuous(continuous_rate: object) -> float:
    return growth.effective_rate(continuous_rate)


def continuous_from_nominal(nominal_rate: object, frequency: object) -> float:
    m = positive_frequency(frequency)
    return m * _log_period(nominal_rate, m)


if __name__ == "__main__":
    for m in (1, 2, 4, 12):
        print(f"m={m:2d}, EAR={effective_annual_rate(0.12, m):.8%}")
    print("Continuous EAR:", f"{effective_from_continuous(0.12):.8%}")
    print("PV at 10% EAR:", continuous_present_value(1210, math.log1p(0.1), 2))
