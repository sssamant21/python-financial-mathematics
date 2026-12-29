"""Independent reference checks for Book 02 Section 20.3."""

from collections.abc import Callable
from itertools import permutations, product
import math
from section_20_03 import (
    covariance_valid_2x2,
    assessment,
    discount_factor,
    present_value,
    future_value,
    account_transition,
    cash_flow_pv,
    portfolio_feasible,
    covariance_quadratic_2x2,
)


def near(a: float, b: float, rel: float = 1e-11, abs_: float = 1e-9) -> None:
    assert math.isfinite(a) and math.isfinite(b)
    assert abs(a - b) <= abs_ + rel * abs(b), (a, b)


def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def grid() -> int:
    count = 0
    for r, f, t, h in product(
        (-0.08, 0.0, 0.04, 0.2),
        (-500.0, 0.0, 100.0, 1000.0),
        (0.0, 0.5, 2.0),
        (0.0, 1.0, 3.0),
    ):
        horizon = t + h
        factor = discount_factor(r, horizon)
        assert factor > 0
        near(factor, discount_factor(r, t) * discount_factor(r, h))
        near(factor, math.exp(-r * horizon))
        pv = present_value(f, r, horizon)
        near(pv, f * math.exp(-r * horizon))
        near(pv, cash_flow_pv([(f / 4, horizon), (3 * f / 4, horizon)], r))
        near(present_value(future_value(f, r, horizon), r, horizon), f)
        higher = present_value(f, r + 0.01, horizon)
        if horizon == 0 or f == 0:
            assert higher == pv
        elif f > 0:
            assert higher < pv
        else:
            assert higher > pv
        first = account_transition(1000, r, f, t)
        final = account_transition(first, r, f, h)
        expected = 1000 * math.exp(r * horizon) + f * (
            math.expm1(r * horizon) / r if r else horizon
        )
        near(final, expected)
        near(account_transition(1000, r, f, horizon), expected)
        count += 1
    return count


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    count = grid()
    for amounts in permutations((1e308, 9e307, -9e307)):
        assert cash_flow_pv([(v, 0) for v in amounts], 0) == 1e308
    rejects(OverflowError, cash_flow_pv, [(1e308, 0), (1e308, 0)], 0)
    rejects(ValueError, cash_flow_pv, [(1,)], 0)
    near(cash_flow_pv([(40, 1), (60, 3)], 0.04), 91.64680376912239)
    assert cash_flow_pv([], 0) == 0
    # Piecewise constant rates and a jump after the first interval.
    near(discount_factor(0.02, 1) * discount_factor(0.06, 2), math.exp(-0.14))
    prefix = account_transition(1000, 0, 200, 2)
    assert account_transition(prefix - 50, 0, 200, 3) - 1000 == 950
    for x, y in product(range(-3, 4), repeat=2):
        expected = x * x + y * y + (x + y) ** 2
        assert covariance_quadratic_2x2(2, 3, -1, 2, x, y) == expected
        assert covariance_quadratic_2x2(2, 1, 1, 2, x, y) == expected
        # A quarter-turn preserves squared Euclidean length.
        u, v = -y, x
        assert u * u + v * v == x * x + y * y
    assert covariance_valid_2x2(2, 1, 1, 2)
    assert covariance_valid_2x2(1, 1, 1, 1)
    assert covariance_valid_2x2(0, 0, 0, 0)
    assert covariance_valid_2x2(1e308, 1e308, 1e308, 1e308)
    assert not covariance_valid_2x2(2, 3, -1, 2)
    assert not covariance_valid_2x2(1, 2, 2, 1)
    assert not covariance_valid_2x2(-1, 0, 0, -1)
    assert not covariance_valid_2x2(1, math.nextafter(1, 2), math.nextafter(1, 2), 1)
    rejects(ValueError, covariance_valid_2x2, 1, 0, 0, math.nan)
    assert portfolio_feasible([-1e-12, 1.0])
    assert not portfolio_feasible([-1e-12, 1.0], 0)
    assert not portfolio_feasible([0.1, 0.9], 0)
    a = assessment()
    near(a["discount_zero_horizon"], 1)
    near(discount_factor(0, 5), 1)
    near(a["discount_composition_left"], a["discount_composition_right"])
    near(a["discount_composition_left"], math.exp(-0.2))
    near(a["pv_split_left"], a["pv_split_right"])
    near(a["pv_split_left"], 100 * math.exp(-0.08))
    near(cash_flow_pv([(40, 2), (60, 2)], 0.04), 100 * math.exp(-0.08))
    near(a["pv_future_round_trip"], 1000)
    near(present_value(future_value(250, 0.03, 3), 0.03, 3), 250)
    near(a["account_composition_left"], a["account_composition_right"])
    near(
        a["account_composition_left"],
        1000 * math.exp(0.2) + 200 * math.expm1(0.2) / 0.04,
    )
    near(account_transition(1000, 0, 200, 5) - 1000, 1000)
    assert a["portfolio_feasible"] is True
    assert portfolio_feasible([0.4, 0.6])
    assert not portfolio_feasible([-0.1, 1.1])
    assert not portfolio_feasible([0.4, 0.5])
    near(covariance_quadratic_2x2(1, 2, 2, 1, 1, -1), -2)
    near(covariance_quadratic_2x2(2, 1, 1, 2, 1, -1), 2)
    rejects(ValueError, discount_factor, 0.04, -1)
    rejects(ValueError, account_transition, 1000, 0.04, 200, -1)
    rejects(ValueError, portfolio_feasible, [0.4, 0.6], -1)
    rejects(ValueError, portfolio_feasible, [])
    rejects(TypeError, present_value, True, 0.04, 2)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print(
        f"PASS Section 20.3 including {count} invariant scenarios, 6 cash-flow orders and 49 vectors"
    )


if __name__ == "__main__":
    run()
