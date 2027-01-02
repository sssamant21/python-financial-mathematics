"""Chapter 3 cumulative assessment. Run with assertions enabled."""
from fractions import Fraction as F
from typing import Callable, ParamSpec

from section_3_01 import attainable_profits
from section_3_02 import slope_between
from section_3_03 import affine, compose
from section_3_04 import quantity_from_profit, restricted_square, inverse_restricted_square
from section_3_05 import marginal_tier_fee
from section_3_06 import analyze, all_units_revenue
from section_3_07 import quadratic, discrete_shape
from section_3_08 import present_value
from section_3_09 import explore, number, whole_nonnegative

P = ParamSpec("P")


def rejects(exc: type[Exception], fn: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def fee(amount: object) -> F:
    """Exercise 6 uses 3% above 100, unlike the 2% in Section 3.5."""
    a = number(amount)
    if a < 0:
        raise ValueError("negative transaction")
    return a/100 if a <= 100 else 1 + 3*(a-100)/100


def fixed_cost(quantity: object) -> F:
    """Exercise 12 charges 90 starting with item six."""
    q = whole_nonnegative(quantity, "quantity")
    return F(50 if q <= 5 else 90)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    # A. Functions and inverses.
    values = attainable_profits(price=12, unit_cost=0, fixed_cost=30, capacity=5)
    assert values == tuple(map(F, (-30, -18, -6, 6, 18, 30)))
    assert analyze(values)["argmin"] == (0,) and analyze(values)["argmax"] == (5,)
    g, h = affine(2, 5), affine("1/2", 0)
    assert compose(h, g)(10) == F(25, 2) and compose(g, h)(10) == 15
    params = dict(price=8, unit_cost=0, fixed_cost=40)
    assert quantity_from_profit(24, **params)["quantity"] == 8
    miss = quantity_from_profit(20, **params)
    assert miss["kind"] == "not_in_range" and miss["algebraic_quantity"] == F(15, 2)
    assert (-2)**2 == restricted_square(2) == 4
    assert inverse_restricted_square(4)["x"] == 2
    assert h(4) == 2 and F(1, 2*4) == F(1, 8)

    # B. Check the slopes adjoining the fee threshold on each side.
    assert fee(100) == 1 and fee(150) == F(5, 2) and marginal_tier_fee(150) == 2
    for delta in (F(1, 100), F(1, 10**100)):
        assert slope_between((100-delta, fee(100-delta)), (100, 1)) == F(1, 100)
        assert slope_between((100, 1), (100+delta, fee(100+delta))) == F(3, 100)
    rejects(ValueError, fee, -1)
    sales = [all_units_revenue(n, 10, 15, 12) for n in (9, 10, 11)]
    assert sales == list(map(F, (135, 120, 132)))
    assert not analyze(sales)["nondecreasing"] and not analyze(sales)["nonincreasing"]
    step = explore(price=10, unit_cost=0, fixed_cost=50, capacity=9,
                   expansion_after=5, expansion_cost=40)
    assert tuple(step["rows"][n][3] for n in (5, 6, 9)) == (F(0), F(-30), F(0))
    increasing = analyze(7*n-21 for n in range(9))
    assert increasing["strictly_increasing"] and increasing["minimum"] == -21
    assert increasing["maximum"] == 35
    profits = [14*n-(n*n+4*n+20) for n in range(11)]
    assert all(quadratic(n, -1, 10, -20) == p for n, p in enumerate(profits))
    assert analyze(profits)["argmax"] == (5,) and max(profits) == 5

    # C. Contracts, rejection paths and equally spaced observations.
    assert present_value(110, "1/10") == 100
    assert present_value(110, "1/10") * F(11, 10) == 110
    assert tuple(step["rows"][n][2] for n in (0, 4, 5, 6)) == tuple(map(F, (50, 50, 50, 90)))
    for q in (0, 4, 5, 6):
        assert fixed_cost(q) == step["rows"][q][2]
    for bad in (-1, F(1, 2)):
        rejects(ValueError, fixed_cost, bad)
        rejects(ValueError, explore, price=10, unit_cost=0, fixed_cost=50,
                capacity=bad, expansion_after=5, expansion_cost=40)
    series = [3, 6, 11, 18, 27]
    assert analyze(series)["differences"] == tuple(map(F, (3, 5, 7, 9)))
    shape = discrete_shape(series)
    assert shape["strictly_convex_on_grid"] and shape["second_differences"] == (F(2),)*3
    rejects(ValueError, present_value, 100, -1)
    rejects(TypeError, present_value, 100, 0.1)
    rejects(TypeError, number, 0.1)

    # D. Separate the expansion at 6 from the all-units discount at 7.
    model = explore(price=25, unit_cost=15, fixed_cost=40, capacity=8,
                    expansion_after=5, expansion_cost=30)
    assert len(model["rows"]) == 9
    for i, (n, revenue, cost, gain) in enumerate(model["rows"]):
        assert n == i and revenue == 25*n and cost == 40+15*n+30*int(n > 5)
        assert revenue-cost == gain
    assert model["increments"] == (F(10),)*5 + (F(-20), F(10), F(10))
    assert model["break_even"] == (4, 7) and model["argmax"] == (5, 8)
    assert model["maximum_profit"] == 10 and not model["nondecreasing"]
    revised = [all_units_revenue(n, 7, 25, 23)-cost for n, _, cost, _ in model["rows"]]
    assert revised == list(map(F, (-40, -30, -20, -10, 0, 10, -10, -14, -6)))
    assert tuple(i for i, gain in enumerate(revised) if gain == 0) == (4,)
    assert analyze(revised)["argmax"] == (5,)
    rejects(ValueError, explore, price=25, unit_cost=15, fixed_cost=40, capacity=-1)
    print("PASS: Section 3.10 cumulative assessment")


if __name__ == "__main__":
    run()
