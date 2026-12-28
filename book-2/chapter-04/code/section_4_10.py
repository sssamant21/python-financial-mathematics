"""Section 4.10: Chapter 04 integrated numerical assessment."""
import math

from collections.abc import Iterable

from section_4_02 import finite as finite
import section_4_02 as growth
import section_4_03 as logs
import section_4_04 as rates
import section_4_05 as inverse
import section_4_06 as portfolio
from section_4_04 import (
    periodic_future_value as periodic_future_value,
    effective_annual_rate as effective_annual_rate,
)


def positive(value: object, name: str) -> float:
    return logs.finite_positive(value, name)


def continuous_from_effective(ear: object) -> float:
    return rates.continuous_from_effective(ear)


def continuous_future_value(principal: object, rate: object, years: object) -> float:
    return growth.continuous_value(principal, rate, years)


def doubling_periods(periodic_rate: object) -> float:
    return inverse.periods_to_target(1, 2, positive(periodic_rate, "periodic_rate"))


def cumulative_log_return(returns: Iterable[object]) -> float:
    return portfolio.cumulative_log_return(returns)


def cumulative_simple_return(returns: Iterable[object]) -> float:
    return portfolio.cumulative_simple_return(returns)


def implied_continuous_rate(initial: object, final: object, years: object) -> float:
    return growth.continuous_rate(initial, final, years)


def relative_fv_change(rate_delta: object, years: object) -> float:
    delta = finite(rate_delta, "rate_delta")
    t = finite(years, "years")
    if t < 0:
        raise ValueError("years must be nonnegative")
    exponent = delta * t
    if not math.isfinite(exponent) or (delta and t and not exponent):
        raise OverflowError("rate shock outside float range")
    return growth.effective_rate(exponent)


def answers() -> dict[str, float]:
    assets = (.2, -.05)
    weights = (.4, .6)
    return {
        "doubling_first_posting": inverse.first_period_at_least(1, 2, .06),
        "three_period_log_return": cumulative_log_return((.15, -.1, .05)),
        "portfolio_simple_return": portfolio.portfolio_simple_return(assets, weights),
        "portfolio_log_return": portfolio.portfolio_log_return(assets, weights),
        "weighted_asset_logs": math.fsum(w * math.log1p(r) for w, r in zip(weights, assets)),
        "sensitivity_linear_20yr_15bp": 20 * .0015,
        "tiny_log_return": math.log1p(1e-16),
        "quarterly_future_value": periodic_future_value(5000, 0.08, 4, 12),
        "quarterly_ear": effective_annual_rate(0.08, 4),
        "present_value_at_10pct_ear": rates.periodic_present_value(1210, .1, 1, 2),
        "continuous_rate_from_7pct_ear": continuous_from_effective(0.07),
        "doubling_periods_at_6pct": doubling_periods(0.06),
        "implied_continuous_rate": implied_continuous_rate(1000, 1250, 4),
        "three_period_simple_return": cumulative_simple_return((0.15, -0.1, 0.05)),
        "loss_recovery_return": 1 / 0.7 - 1,
        "sensitivity_exact_20yr_15bp": relative_fv_change(0.0015, 20),
    }

if __name__ == "__main__":
    import json
    print(json.dumps(answers(), indent=2, allow_nan=False))
