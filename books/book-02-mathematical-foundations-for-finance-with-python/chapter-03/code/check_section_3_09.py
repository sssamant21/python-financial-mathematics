"""Reference checks for Section 3.9 Financial Function Explorer."""
from itertools import product
from typing import Callable, ParamSpec
from fractions import Fraction as F
from section_3_09 import number, explore, table
from section_3_06 import analyze
from section_3_07 import discrete_shape
from section_3_08 import profit

P = ParamSpec("P")


def rejects(error: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    baseline = explore(price=25, unit_cost=15, fixed_cost=40, capacity=8)
    assert len(baseline["rows"]) == 9
    assert baseline["rows"][0] == (0, F(0), F(40), F(-40))
    assert baseline["rows"][4] == (4, F(100), F(100), F(0))
    assert baseline["rows"][8] == (8, F(200), F(160), F(40))
    assert baseline["break_even"] == (4,)
    assert baseline["argmax"] == (8,)
    assert baseline["maximum_profit"] == 40
    assert baseline["minimum_profit"] == -40
    assert baseline["nondecreasing"] and baseline["concave_on_grid"]
    assert baseline["convex_on_grid"]
    assert baseline["increments"] == (F(10),)*8
    assert "4 | 100 | 100 | 0" in table(baseline)
    stepped = explore(price=25, unit_cost=15, fixed_cost=40, capacity=8,
                      expansion_after=5, expansion_cost=30)
    assert stepped["rows"][5] == (5, F(125), F(115), F(10))
    assert stepped["rows"][6] == (6, F(150), F(160), F(-10))
    assert stepped["increments"][5] == -20
    assert not stepped["nondecreasing"]
    assert stepped["break_even"] == (4, 7)
    assert stepped["argmax"] == (5, 8)
    assert stepped["maximum_profit"] == 10
    assert not stepped["convex_on_grid"]
    assert not stepped["concave_on_grid"]
    assert explore(price=10, unit_cost=10, fixed_cost=0, capacity=2)["break_even"] == (0, 1, 2)
    assert explore(price=5, unit_cost=10, fixed_cost=20, capacity=2)["argmax"] == (0,)
    assert explore(price=10, unit_cost=5, fixed_cost=5, capacity=0)["rows"] == ((0, F(0), F(5), F(-5)),)
    for result in (baseline, stepped):
        assert all(r - c == p for _, r, c, p in result["rows"])
        assert all(result["rows"][i+1][3]-result["rows"][i][3] == d
                   for i, d in enumerate(result["increments"]))
    rejects(ValueError, explore, price=-1, unit_cost=5, fixed_cost=0, capacity=2)
    rejects(ValueError, explore, price=10, unit_cost=5, fixed_cost=0, capacity="3/2")
    rejects(ValueError, explore, price=10, unit_cost=5, fixed_cost=0, capacity=2,
            expansion_after=-1)
    rejects(TypeError, number, 0.1)
    rejects(TypeError, number, True)
    assert stepped["nonnegative_profit"] == (4, 5, 7, 8)
    assert explore(price=25, unit_cost=15, fixed_cost=50, capacity=8)["break_even"] == (5,)
    limited = explore(price=25, unit_cost=15, fixed_cost=40, capacity=6,
                      expansion_after=5, expansion_cost=30)
    assert limited["maximum_profit"] == 10 and limited["argmax"] == (5,)
    rejects(ValueError, explore, price=1, unit_cost=0, fixed_cost=0, capacity=3,
            expansion_cost=1)
    for bad in (-1, "1/2"):
        rejects(ValueError, explore, price=1, unit_cost=0, fixed_cost=0,
                capacity=3, expansion_after=bad, expansion_cost=1)
    for bad_cost in (-1, "1/0", "bad"):
        rejects(ValueError, explore, price=1, unit_cost=0, fixed_cost=0,
                capacity=3, expansion_after=1, expansion_cost=bad_cost)
    for invalid in (True, 0.5):
        rejects(TypeError, explore, price=1, unit_cost=0, fixed_cost=0,
                capacity=3, expansion_after=invalid, expansion_cost=1)

    # Compare against independent chapter functions and the algebraic step size.
    for price, cost, fixed, cap, threshold, extra in product(
        (0, 1, 3), (0, 1, 3), (F(0), F(1, 2)), range(7), (0, 1, 3, 6), (F(0), F(3, 2), F(3))
    ):
        report = explore(price=price, unit_cost=cost, fixed_cost=fixed,
                         capacity=cap, expansion_after=threshold, expansion_cost=extra)
        gains = [profit(n, price=price, variable_cost=cost, fixed_cost=fixed)
                 - extra*int(n > threshold) for n in range(cap+1)]
        assert len(report["rows"]) == cap+1
        for i, (n, revenue, expense, gain) in enumerate(report["rows"]):
            assert n == i and revenue == price*n and gain == gains[n] == revenue-expense
        assert report["break_even"] == tuple(i for i, g in enumerate(gains) if g == 0)
        assert report["nonnegative_profit"] == tuple(i for i, g in enumerate(gains) if g >= 0)
        summary = analyze(gains)
        assert report["minimum_profit"] == summary["minimum"]
        assert report["maximum_profit"] == summary["maximum"]
        assert report["argmin"] == summary["argmin"] and report["argmax"] == summary["argmax"]
        assert report["nondecreasing"] == summary["nondecreasing"]
        assert report["nonincreasing"] == summary["nonincreasing"]
        assert report["increments"] == summary["differences"]
        assert report["increments"] == tuple(
            F(price-cost) - extra*int(i == threshold) for i in range(cap))
        if cap < 2:
            assert report["convex_on_grid"] is None and report["concave_on_grid"] is None
        else:
            shape = discrete_shape(gains)
            assert report["convex_on_grid"] == shape["convex_on_grid"]
            assert report["concave_on_grid"] == shape["concave_on_grid"]
    print("PASS: Section 3.9 reference checks")

if __name__ == "__main__":
    run()
