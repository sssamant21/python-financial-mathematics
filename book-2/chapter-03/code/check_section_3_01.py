"""Exact reference checks for Book 02 Section 3.1."""
from typing import Callable, ParamSpec
from fractions import Fraction as F
from section_3_01 import (q, profit, discounted_value, attainable_profits,
                          classify_profit_range)


P = ParamSpec("P")


def raises(error: type[Exception], fn: Callable[P, object], *args: P.args,
           **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError(f"expected {error.__name__}")


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    assert profit(12, price=20, unit_cost=8, fixed_cost=60) == 84
    assert profit(0, price=20, unit_cost=8, fixed_cost=60) == -60
    assert attainable_profits(price=20, unit_cost=8, fixed_cost=60,
                              capacity=4) == tuple(map(F, (-60, -48, -36, -24, -12)))
    assert discounted_value(110, "0.10") == 100
    assert discounted_value(-110, "0.10") == -100
    assert classify_profit_range(price=20, unit_cost=8, fixed_cost=60) == {
        "kind": "discrete_increasing", "first": F(-60), "step": F(12)}
    assert classify_profit_range(price=8, unit_cost=8, fixed_cost=60) == {
        "kind": "singleton", "value": F(-60)}
    assert classify_profit_range(price=5, unit_cost=8, fixed_cost=60) == {
        "kind": "discrete_decreasing", "first": F(-60), "step": F(-3)}
    raises(ValueError, profit, -1, price=20, unit_cost=8, fixed_cost=60)
    raises(ValueError, profit, "1/2", price=20, unit_cost=8, fixed_cost=60)
    assert profit("1/2", price=20, unit_cost=8, fixed_cost=60,
                  whole_units=False) == -54
    raises(ValueError, discounted_value, 100, -1)
    raises(ValueError, discounted_value, 100, -2)
    raises(ValueError, attainable_profits, price=20, unit_cost=8,
           fixed_cost=60, capacity="3/2")
    raises(TypeError, q, True)
    raises(TypeError, q, 0.1)
    for flag in (None, 0, 1, "", "False"):
        raises(TypeError, profit, "1/2", price=20, unit_cost=8,
               fixed_cost=60, whole_units=flag)
    raises(ValueError, attainable_profits, price=1, unit_cost=0, fixed_cost=1, capacity=-1)
    for values in ((-1, 0, 0), (0, -1, 0), (0, 0, -1)):
        price, cost, fixed = values
        raises(ValueError, attainable_profits, price=price, unit_cost=cost,
               fixed_cost=fixed, capacity=0)
        raises(ValueError, classify_profit_range, price=price, unit_cost=cost,
               fixed_cost=fixed)
    # Compare the distinct image against revenue minus each cost separately.
    for i in range(6):
        for j in range(6):
            p, v = F(i, 2), F(j, 2)
            for f in (F(0), F(1, 3), F(20)):
                spec = classify_profit_range(price=p, unit_cost=v, fixed_cost=f)
                for cap in range(9):
                    outputs = attainable_profits(price=p, unit_cost=v, fixed_cost=f, capacity=cap)
                    expected = {p*n - v*n - f for n in range(cap+1)}
                    assert len(outputs) == len(expected) and set(outputs) == expected
                    assert outputs == tuple(sorted(expected, reverse=p < v))
                    if p == v:
                        assert spec == {"kind": "singleton", "value": -f}
                    else:
                        assert spec["first"] == -f and spec["step"] == p-v
                        assert spec["kind"] == ("discrete_increasing" if p > v
                                                else "discrete_decreasing")
    for k in range(-5, 6):
        for gross in (F(1, 10**30), F(1, 2), F(1), F(11, 10), F(10**30)):
            value = discounted_value(k, gross-1)
            assert value * gross == k
            if k:
                assert F(k)/value - 1 == gross-1
    raises(ValueError, discounted_value, 0, -1)
    raises(ValueError, discounted_value, 1, -1-F(1, 10**30))
    assert profit("5/6", price=20, unit_cost=8, fixed_cost=60, whole_units=False) == -50
    assert discounted_value(100, 1) == 50
    assert attainable_profits(price=5, unit_cost=0, fixed_cost=20, capacity=5) == tuple(
        map(F, (-20, -15, -10, -5, 0, 5)))
    print("PASS: Section 3.1 reference checks")


if __name__ == "__main__":
    run()
