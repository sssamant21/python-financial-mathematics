"""Section 3.8: executable contract and invariant checks."""
from collections.abc import Callable
from fractions import Fraction as F
from itertools import combinations, product
from typing import ParamSpec

from section_3_08 import rational, present_value, profit

P = ParamSpec("P")


def rejects(error: type[Exception], fn: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError(f"expected {error.__name__}")


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    assert present_value(110, "1/10") == present_value(110, "0.10") == 100
    assert present_value(110, 10) == 10
    assert present_value(0, 0) == 0
    assert present_value(100, "-1/2") == 200
    assert profit(4, price=25, variable_cost=15, fixed_cost=40) == 0
    assert profit(0, price=25, variable_cost=15, fixed_cost=40) == -40
    assert profit("4.0", price=25, variable_cost=15, fixed_cost=40) == 0

    epsilon = F(1, 10**100)
    amounts = (F(0), epsilon, F(1, 3), F(1), F(100), F(110), F(10**50))
    rates = (-1+epsilon, F(-1, 2), -epsilon, F(0), epsilon, F(1, 10), F(2), F(10))
    for cash in amounts:
        assert present_value(cash, 0) == cash
        for rate in rates:
            pv = present_value(cash, rate)
            assert type(pv) is F and pv >= 0 and pv*(1+rate) == cash
        for low, high in combinations(rates, 2):
            assert low < high
            left, right = present_value(cash, low), present_value(cash, high)
            if cash > 0:
                assert left > right
            else:
                assert left == right == 0
    for a, b, r in product(amounts, amounts, rates):
        assert present_value(a+b, r) == present_value(a, r) + present_value(b, r)
    for p, v, f, n in product(range(5), range(5), (F(0), F(1, 3), F(40)), range(20)):
        result = profit(n, price=p, variable_cost=v, fixed_cost=f)
        assert type(result) is F and result == p*n - (v*n + f)
        assert result + f == (p-v)*n
        assert profit(n+1, price=p, variable_cost=v, fixed_cost=f) - result == p-v

    for invalid_rate in (-1, -2, -1-epsilon):
        rejects(ValueError, present_value, 0, invalid_rate)
        rejects(ValueError, present_value, 100, invalid_rate)
    rejects(ValueError, present_value, -1, 0)
    for bad in (-1, "1/2", 1-epsilon, 1+epsilon):
        rejects(ValueError, profit, bad, price=25, variable_cost=15, fixed_cost=40)
    for invalid in (-1, "1/0", "10%", "", "NaN"):
        rejects(ValueError, profit, 1, price=invalid, variable_cost=0, fixed_cost=0)
        rejects(ValueError, profit, 1, price=0, variable_cost=invalid, fixed_cost=0)
        rejects(ValueError, profit, 1, price=0, variable_cost=0, fixed_cost=invalid)
        rejects(ValueError, present_value, 100, invalid)
    for unsupported in (True, False, 0.1, 1.0, None):
        rejects(TypeError, rational, unsupported)
        rejects(TypeError, present_value, 100, unsupported)
        rejects(TypeError, present_value, unsupported, 0)
        rejects(TypeError, profit, unsupported, price=1, variable_cost=0, fixed_cost=0)
    print("PASS: Section 3.8 reference checks")


if __name__ == "__main__":
    run()
