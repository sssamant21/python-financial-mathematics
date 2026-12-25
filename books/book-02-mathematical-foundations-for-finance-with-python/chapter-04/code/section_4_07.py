"""Section 4.7 — stable numerical evaluation for financial growth."""
import math

from collections.abc import Iterable

from section_4_02 import finite as finite
from section_4_03 import simple_return_from_log
import section_4_04 as compounding
import section_4_06 as returns_lab


def log_change(simple_return: object) -> float:
    return returns_lab.period_log_return(simple_return)


def simple_change(log_return: object) -> float:
    return simple_return_from_log(log_return)


def cumulative_log_change(returns: Iterable[object]) -> float:
    return returns_lab.cumulative_log_return(returns)


def cumulative_simple_change(returns: Iterable[object]) -> float:
    return simple_change(cumulative_log_change(returns))


def log_periodic_factor(nominal_rate: object, frequency: object, periods: object) -> float:
    n = compounding.periods_count(periods)
    return n * compounding._log_period(nominal_rate, frequency)


def effective_annual_rate(nominal_rate: object, frequency: object) -> float:
    return simple_change(log_periodic_factor(nominal_rate, frequency, frequency))


def periodic_factor(nominal_rate: object, frequency: object, periods: object) -> float:
    return compounding.periodic_factor(nominal_rate, frequency, periods)


def continuous_ear(rate: object) -> float:
    return simple_change(rate)


def continuous_from_ear(ear: object) -> float:
    return log_change(ear)


if __name__ == "__main__":
    small = 1e-16
    print("Naive log:", math.log(1 + small))
    print("Stable log:", log_change(small))
    print("Monthly EAR at 12% nominal:", effective_annual_rate(0.12, 12))
    print("Cumulative return (+100%, -50%):",
          cumulative_simple_change((1.0, -0.5)))
