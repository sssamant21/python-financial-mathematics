"""Deterministic reference checks for the Chapter 02 break-even project."""

from fractions import Fraction
from itertools import product
from collections.abc import Callable
import json
from section_2_09 import (
    rational,
    model,
    profit,
    solve_quantity,
    minimum_quantity,
    solve_price,
)


def run() -> None:
    if not __debug__:
        raise RuntimeError("run without -O: assertions required")
    counts: dict[str, int] = {}

    def count(key: str) -> None:
        counts[key] = counts.get(key, 0) + 1

    m = model(price=25, variable_cost=15, fixed_cost=1200)
    assert m["contribution"] == 10
    assert solve_quantity(m) == {
        "kind": "unique",
        "quantity": Fraction(120),
        "residual": Fraction(0),
    }
    assert profit(m, 120) == 0
    assert profit(m, 145) == 250
    result = minimum_quantity(m, 255)
    assert result["quantity"] == 146
    assert profit(m, 145) < 255 <= profit(m, 146)
    assert solve_quantity(m, 255, whole_units=True)["kind"] == "no_integer_solution"
    assert solve_quantity(m, 255)["quantity"] == Fraction(291, 2)
    assert (
        solve_price(quantity=150, variable_cost=15, fixed_cost=1200, target_profit=300)[
            "price"
        ]
        == 25
    )
    assert (
        solve_price(quantity=0, variable_cost=15, fixed_cost=1200, target_profit=-1200)[
            "kind"
        ]
        == "all"
    )
    assert (
        solve_price(quantity=0, variable_cost=15, fixed_cost=1200, target_profit=0)[
            "kind"
        ]
        == "none"
    )
    zero = model(price=10, variable_cost=10, fixed_cost=0)
    assert solve_quantity(zero)["kind"] == "all"
    assert minimum_quantity(zero)["quantity"] == 0
    zero_cost = model(price=10, variable_cost=10, fixed_cost=100)
    assert solve_quantity(zero_cost)["kind"] == "none"
    assert minimum_quantity(zero_cost)["kind"] == "none"
    negative = model(price=5, variable_cost=8, fixed_cost=10)
    assert solve_quantity(negative)["kind"] == "outside_domain"
    assert minimum_quantity(negative)["kind"] == "none"
    assert minimum_quantity(negative, -10)["quantity"] == 0
    assert solve_quantity(m, -1300)["kind"] == "outside_domain"
    assert minimum_quantity(m, -1300)["quantity"] == 0
    assert (
        solve_price(quantity=1, variable_cost=0, fixed_cost=10, target_profit=-20)[
            "kind"
        ]
        == "outside_domain"
    )
    for bad in (True, 0.1):
        try:
            rational(bad)
        except TypeError:
            pass
        else:
            raise AssertionError("invalid type accepted")
    for negative_price in (-1, "-1/2"):
        try:
            model(price=negative_price, variable_cost=0, fixed_cost=0)
        except ValueError:
            pass
        else:
            raise AssertionError("negative input accepted")
    # Invariant: all unique exact results satisfy the original equation.
    for price in (10, 20, 30):
        for cost in (0, 5, 15):
            mm = model(price=price, variable_cost=cost, fixed_cost=100)
            result = solve_quantity(mm)
            if result["kind"] == "unique":
                assert profit(mm, result["quantity"]) == 0
    # Enumerate candidate quantities. With these inputs a positive margin
    # is at least 1/2 and F+T is at most 12, so 24 suffices.
    for p, v, f, t in product(
        [Fraction(0), Fraction(1, 2), Fraction(2), Fraction(4)],
        [0, 1, 2, 4],
        [0, 1, 5],
        [-7, -5, -1, 0, 1, 7],
    ):
        data = model(price=p, variable_cost=v, fixed_cost=f)
        values = [p * i - (v * i + f) for i in range(25)]
        exact = solve_quantity(data, t, whole_units=True)
        feasible = minimum_quantity(data, t)
        matches = [i for i, val in enumerate(values) if val == t]
        if len(matches) == 25:
            assert exact["kind"] == "all"
        elif matches:
            assert exact["kind"] == "unique" and exact["quantity"] == matches[0]
        else:
            assert exact["kind"] in ("none", "outside_domain", "no_integer_solution")
        best = next((i for i, val in enumerate(values) if val >= t), None)
        if best is None:
            assert feasible["kind"] == "none"
        else:
            assert feasible["quantity"] == best and feasible["profit"] == values[best]
        count("enumerated_models")
        for k in [Fraction(1, 1000), Fraction(100)]:
            changed = model(price=k * p, variable_cost=k * v, fixed_cost=k * f)
            assert solve_quantity(changed, k * t, whole_units=True) == exact
            shifted = minimum_quantity(changed, k * t)
            assert shifted["kind"] == feasible["kind"]
            if best is not None:
                assert (
                    shifted["quantity"] == best
                    and shifted["profit"] == k * values[best]
                )
            count("currency_rescalings")
        for qty in [Fraction(1), Fraction(3, 2), Fraction(10)]:
            got = solve_price(
                quantity=qty,
                variable_cost=v,
                fixed_cost=f,
                target_profit=p * qty - (v * qty + f),
            )
            assert (
                got["kind"] == "unique" and got["price"] == p and got["residual"] == 0
            )
            count("price_recoveries")
    ex = model(price=40, variable_cost=28, fixed_cost=960)
    assert solve_quantity(ex)["quantity"] == 80 and profit(ex, 80) == 0
    assert (
        minimum_quantity(ex, 125)["quantity"] == 91
        and profit(ex, 90) == 120
        and profit(ex, 91) == 132
    )
    assert (40 - 28) * 91 - 132 == 960
    flat = model(price=10, variable_cost=10, fixed_cost=50)
    assert (
        solve_quantity(flat, -50)["kind"] == "all"
        and solve_quantity(flat)["kind"] == "none"
    )
    for sign in [-1, 0, 1]:
        near = Fraction(10**30) + Fraction(sign, 10**30)
        minimum = minimum_quantity(m, near * 10 - 1200)
        assert minimum["quantity"] == 10**30 + int(sign > 0)
        count("ceiling_boundaries")
    stale = dict(m)
    stale["price"] = Fraction(30)
    invalid: list[tuple[Callable[[], object], type[Exception]]] = [
        (lambda: profit(stale, 120), ValueError),
        (lambda: solve_quantity(stale), ValueError),
        (lambda: minimum_quantity(stale), ValueError),
        (lambda: solve_quantity({}), ValueError),
        (lambda: minimum_quantity(m, 255, whole_units="False"), TypeError),
        (lambda: solve_quantity(m, whole_units=1), TypeError),
        (lambda: profit(m, -1), ValueError),
        (lambda: solve_price(quantity=-1, variable_cost=1, fixed_cost=1), ValueError),
        (lambda: solve_quantity(m, True), TypeError),
        (lambda: minimum_quantity(m, 0.1), TypeError),
        (lambda: model(price=0, variable_cost=-1, fixed_cost=0), ValueError),
        (lambda: model(price=0, variable_cost=0, fixed_cost=-1), ValueError),
    ]
    for call, exc in invalid:
        try:
            call()
        except exc:
            pass
        else:
            raise AssertionError("invalid input accepted")
        count("additional_rejections")
    print("PASS: " + json.dumps(counts, sort_keys=True))


if __name__ == "__main__":
    run()
