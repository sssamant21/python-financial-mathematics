"""Chapter 02 project: exact break-even and formula-rearrangement analyzer."""

from fractions import Fraction
from typing import Literal, NotRequired, TypedDict
from collections.abc import Mapping


class Model(TypedDict):
    price: Fraction
    variable_cost: Fraction
    fixed_cost: Fraction
    contribution: Fraction


class Result(TypedDict):
    kind: Literal[
        "unique", "all", "none", "no_integer_solution", "outside_domain", "minimum"
    ]
    quantity: NotRequired[Fraction]
    algebraic_quantity: NotRequired[Fraction]
    price: NotRequired[Fraction]
    algebraic_price: NotRequired[Fraction]
    residual: NotRequired[Fraction]
    profit: NotRequired[Fraction]


def rational(value: object) -> Fraction:
    if (
        type(value) is not int
        and type(value) is not str
        and type(value) is not Fraction
    ):
        raise TypeError("expected int, rational string, or Fraction")
    return Fraction(value)


def model(*, price: object, variable_cost: object, fixed_cost: object) -> Model:
    p, v, f = map(rational, (price, variable_cost, fixed_cost))
    if p < 0 or v < 0 or f < 0:
        raise ValueError("prices and costs must be nonnegative")
    return {"price": p, "variable_cost": v, "fixed_cost": f, "contribution": p - v}


def checked_model(m: Mapping[str, object]) -> Model:
    if set(m) != {"price", "variable_cost", "fixed_cost", "contribution"}:
        raise ValueError("expected the four fields returned by model()")
    validated = model(
        price=m["price"], variable_cost=m["variable_cost"], fixed_cost=m["fixed_cost"]
    )
    if rational(m["contribution"]) != validated["contribution"]:
        raise ValueError("contribution does not match price minus variable cost")
    return validated


def profit(m: Mapping[str, object], quantity: object) -> Fraction:
    q = rational(quantity)
    if q < 0:
        raise ValueError("quantity must be nonnegative")
    data = checked_model(m)
    return data["price"] * q - data["variable_cost"] * q - data["fixed_cost"]


def solve_quantity(
    m: Mapping[str, object], target_profit: object = 0, *, whole_units: object = False
) -> Result:
    """Solve exact equality, retaining any inadmissible algebraic root."""
    if type(whole_units) is not bool:
        raise TypeError("whole_units must be Boolean")
    data = checked_model(m)
    target = rational(target_profit)
    margin, required = data["contribution"], data["fixed_cost"] + target
    if margin == 0:
        return {"kind": "all" if required == 0 else "none"}
    q = required / margin
    if q < 0:
        return {"kind": "outside_domain", "algebraic_quantity": q}
    if whole_units and q.denominator != 1:
        return {"kind": "no_integer_solution", "algebraic_quantity": q}
    return {"kind": "unique", "quantity": q, "residual": profit(data, q) - target}


def minimum_quantity(
    m: Mapping[str, object], target_profit: object = 0, *, whole_units: object = True
) -> Result:
    """Find the least nonnegative quantity achieving at least the target."""
    if type(whole_units) is not bool:
        raise TypeError("whole_units must be Boolean")
    data = checked_model(m)
    target = rational(target_profit)
    margin, required = data["contribution"], data["fixed_cost"] + target
    if required <= 0:
        q = Fraction(0)
    elif margin <= 0:
        return {"kind": "none"}
    else:
        q = required / margin
        if whole_units:
            q = Fraction(-(-q.numerator // q.denominator))
    return {"kind": "minimum", "quantity": q, "profit": profit(data, q)}


def solve_price(
    *,
    quantity: object,
    variable_cost: object,
    fixed_cost: object,
    target_profit: object = 0
) -> Result:
    q, v, f, target = map(
        rational, (quantity, variable_cost, fixed_cost, target_profit)
    )
    if q < 0 or v < 0 or f < 0:
        raise ValueError("quantity and costs must be nonnegative")
    if q == 0:
        return {"kind": "all" if target == -f else "none"}
    p = v + (f + target) / q
    if p < 0:
        return {"kind": "outside_domain", "algebraic_price": p}
    return {"kind": "unique", "price": p, "residual": p * q - v * q - f - target}


def show(value: object) -> str:
    return str(value)


def main() -> None:
    m = model(price=25, variable_cost=15, fixed_cost=1200)
    print("Contribution per unit:", show(m["contribution"]))
    print("Break-even:", solve_quantity(m))
    print("Minimum whole units for profit >= 255:", minimum_quantity(m, 255))
    print(
        "Price for 150 units and profit 300:",
        solve_price(quantity=150, variable_cost=15, fixed_cost=1200, target_profit=300),
    )


if __name__ == "__main__":
    main()
