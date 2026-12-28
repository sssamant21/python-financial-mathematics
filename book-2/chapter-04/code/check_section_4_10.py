"""Reference checks for Chapter 04 integrated assessment."""
import math
from decimal import Decimal, localcontext
from typing import Callable, ParamSpec

import section_4_01 as exact
import section_4_05 as inverse
import section_4_07 as stable
import section_4_08 as sensitivity
import section_4_09 as explorer
from section_4_10 import (
    finite, periodic_future_value, effective_annual_rate,
    continuous_from_effective, continuous_future_value, doubling_periods,
    cumulative_log_return, cumulative_simple_return,
    implied_continuous_rate, relative_fv_change, answers)

P = ParamSpec("P")


def close(a: float, b: float, rel: float = 1e-11, absolute: float = 0) -> None:
    assert math.isclose(a, b, rel_tol=rel, abs_tol=absolute), (a, b)

def rejects(error: type[Exception], fn: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    a = answers()
    with localcontext() as ctx:
        ctx.prec = 100
        d = Decimal
        factor = d("1.15") * d(".90") * d("1.05")
        expected = {
            "quarterly_future_value": 5000 * d("1.02")**12,
            "quarterly_ear": d("1.02")**4 - 1,
            "present_value_at_10pct_ear": 1210 / d("1.1")**2,
            "continuous_rate_from_7pct_ear": d("1.07").ln(),
            "doubling_periods_at_6pct": d(2).ln() / d("1.06").ln(),
            "doubling_first_posting": d(12),
            "implied_continuous_rate": d("1.25").ln() / 4,
            "three_period_simple_return": factor - 1,
            "three_period_log_return": factor.ln(),
            "loss_recovery_return": d(3)/7,
            "portfolio_simple_return": d(".05"),
            "portfolio_log_return": d("1.05").ln(),
            "weighted_asset_logs": (2*d("1.2").ln() + 3*d(".95").ln())/5,
            "sensitivity_linear_20yr_15bp": d(15)*20/10000,
            "sensitivity_exact_20yr_15bp": d(".03").exp()-1,
            "tiny_log_return": (1 + d("1e-16")).ln(),
        }
        assert a.keys() == expected.keys()
        for key, value in expected.items():
            close(a[key], float(value))
        assert d("1.06")**11 < 2 < d("1.06")**12
        initial = 1e200
        final = math.nextafter(initial, math.inf)
        close(implied_continuous_rate(initial, final, 1), float((d(final)/d(initial)).ln()))
    assert a["portfolio_log_return"] > a["weighted_asset_logs"]
    assert .00045 < a["sensitivity_exact_20yr_15bp"] - a["sensitivity_linear_20yr_15bp"] < .00046
    assert 1 + 1e-16 == 1 and a["tiny_log_return"] > 0
    close(math.log((-3)**2), 2*math.log(abs(-3)))
    rejects(ValueError, math.log, -3)
    assert math.fsum((1e16, 1., -1e16)) == 1.
    for j in (-.06, 0., .06):
        limit = math.exp(j)
        errors = [abs(periodic_future_value(1, j, m, m) - limit) for m in (1, 12, 365, 10**6)]
        assert errors[-1] < 3e-9
        assert all(b < first for first, b in zip(errors, errors[1:])) if j else not any(errors)
    close(float(exact.future_value(5000, "0.02", 12)), a["quarterly_future_value"])
    close(explorer.periodic_result(5000, .08, 4, 12)["future_value"], a["quarterly_future_value"])
    close(stable.log_change(1e-16), a["tiny_log_return"])
    close(sensitivity.relative_fv_sensitivity_to_rate(20)*.0015, a["sensitivity_linear_20yr_15bp"])
    close(cumulative_simple_return((1e-16, -1e-16)), -1e-32)
    close(implied_continuous_rate(100, 160-60, 1), 0)
    rejects(ValueError, inverse.continuous_time_to_target, 100, 150, -.02)
    rejects(ValueError, inverse.continuous_time_to_target, 100, 100, 0)
    rejects(TypeError, periodic_future_value, 100, .05, 12, 5.5)
    rejects(OverflowError, relative_fv_change, -40, 1)
    rejects(OverflowError, relative_fv_change, 1e-300, 1e-300)
    rejects(OverflowError, effective_annual_rate, -50, 100)
    close(a["quarterly_future_value"], 5000 * 1.02**12)
    close(a["quarterly_ear"], 1.02**4 - 1)
    close(a["present_value_at_10pct_ear"], 1000)
    close(a["continuous_rate_from_7pct_ear"], math.log1p(0.07))
    close(a["doubling_periods_at_6pct"], math.log(2)/math.log1p(0.06))
    assert math.ceil(a["doubling_periods_at_6pct"]) == 12
    close(a["implied_continuous_rate"], math.log(1.25)/4)
    close(a["three_period_simple_return"], 1.15 * 0.9 * 1.05 - 1)
    close(a["loss_recovery_return"], 1/0.7 - 1)
    close(a["sensitivity_exact_20yr_15bp"], math.expm1(0.03))
    close(cumulative_log_return((0.15, -0.1, 0.05)),
          math.log(1.15*0.9*1.05))
    close(cumulative_simple_return((-0.3, 1/0.7 - 1)), 0, absolute=1e-16)
    close(periodic_future_value(1000, 0, 12, 36), 1000)
    close(continuous_future_value(1000, 0, 3), 1000)
    for ear in (-0.2, 0, 0.01, 0.07):
        rate = continuous_from_effective(ear)
        close(continuous_future_value(100, rate, 1), 100*(1+ear))
    close(effective_annual_rate(0.06, 12),
          math.expm1(12*math.log1p(0.06/12)))
    rejects(ValueError, periodic_future_value, 100, -1, 1, 1)
    rejects(ValueError, periodic_future_value, 100, 0.1, 0, 1)
    rejects(ValueError, periodic_future_value, 100, 0.1, 12, -1)
    rejects(ValueError, periodic_future_value, -100, 0.1, 12, 1)
    rejects(ValueError, continuous_from_effective, -1)
    rejects(ValueError, doubling_periods, 0)
    rejects(ValueError, cumulative_log_return, (-1,))
    rejects(ValueError, implied_continuous_rate, 100, 120, 0)
    rejects(ValueError, relative_fv_change, 0.01, -1)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 4.10 integrated reference checks")

if __name__ == "__main__":
    run()
