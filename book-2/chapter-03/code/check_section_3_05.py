"""Section 3.5 reference checks: thresholds, boundaries, and domains."""
from typing import Callable, ParamSpec
from fractions import Fraction as F
from section_3_05 import (rational, flat_tier_fee, marginal_tier_fee,
                          unit_price, volume_revenue, step_fixed_cost,
                          step_profit)


P = ParamSpec("P")


def rejects(error: type[Exception], function: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        function(*args, **kwargs)
    except error:
        return
    raise AssertionError(f"expected {error.__name__}")


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    assert flat_tier_fee("99.99") == 2
    assert flat_tier_fee(100) == 2
    assert flat_tier_fee("100.01") == 5
    assert marginal_tier_fee(0) == 0
    assert marginal_tier_fee(100) == 1
    assert marginal_tier_fee("100.01") == F(5001,5000)
    assert marginal_tier_fee(200) == 3
    assert unit_price(9) == 12 and unit_price(10) == 10
    assert volume_revenue(9) == 108
    assert volume_revenue(10) == 100
    assert volume_revenue(11) == 110
    assert step_fixed_cost(10) == 40
    assert step_fixed_cost(11) == 70
    assert step_profit(10) == 30
    assert step_profit(11) == 7
    assert step_profit(12) == 14
    # Independent allocation into tiers, from 0.00 through 200.00.
    for cents in range(20001):
        a = F(cents, 100)
        assert flat_tier_fee(a) == 2 + 3 * (cents > 10000)
        assert marginal_tier_fee(a) == F(min(cents, 10000) + 2*max(0, cents-10000), 10000)
    for digits in (1, 2, 6, 18, 50, 100):
        delta = F(1, 10**digits)
        assert flat_tier_fee(100-delta) == 2 and flat_tier_fee(100+delta) == 5
        assert marginal_tier_fee(100-delta) == 1-delta/100
        assert marginal_tier_fee(100+delta) == 1+delta/50
    assert 100-flat_tier_fee(100) == 103-flat_tier_fee(103) == 98
    assert F(10001, 100)-flat_tier_fee("100.01") == F(9501, 100)
    for n in (*range(101), 10**50):
        assert volume_revenue(n) == 12*n - (2*n if n >= 10 else 0)
        assert step_fixed_cost(n) == 40 + 30*(n >= 11)
        for price, cost in ((F(12), F(5)), (F(2), F(2)), (F(1, 2), F(3, 2))):
            expected = price*n - cost*n - 40 - 30*(n >= 11)
            assert step_profit(n, price=price, variable_cost=cost) == expected
    assert volume_revenue(10)-volume_revenue(9) == -8
    assert step_profit(11)-step_profit(10) == -23
    for fn in (unit_price, volume_revenue, step_fixed_cost, step_profit):
        for invalid in (-1, "1/2", "9.99", "10.01"):
            rejects(ValueError, fn, invalid)
        rejects(TypeError, fn, True)
        rejects(TypeError, fn, 10.0)
    rejects(ValueError, step_profit, 11, price=-1)
    rejects(ValueError, step_profit, 11, variable_cost=-1)
    rejects(TypeError, step_profit, 11, price=True)
    rejects(TypeError, step_profit, 11, variable_cost=0.1)
    rejects(ValueError, flat_tier_fee, -1)
    rejects(ValueError, marginal_tier_fee, -1)
    rejects(ValueError, unit_price, "1/2")
    rejects(ValueError, step_fixed_cost, "10.5")
    rejects(TypeError, rational, 0.1)
    rejects(TypeError, rational, True)
    print("PASS: Section 3.5 reference checks")


if __name__ == "__main__":
    run()
