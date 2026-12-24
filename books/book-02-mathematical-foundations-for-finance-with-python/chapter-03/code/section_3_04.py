"""Section 3.4: exact inverse functions with explicit domains."""
from fractions import Fraction
from math import isqrt
from typing import Literal, NotRequired, TypedDict


class Result(TypedDict):
    kind: Literal["all", "none", "unique", "outside_domain", "not_in_range",
                  "irrational_or_unrepresented"]
    x: NotRequired[Fraction]
    input: NotRequired[Fraction]
    quantity: NotRequired[Fraction]
    algebraic_quantity: NotRequired[Fraction]


def rational(value: object) -> Fraction:
    if type(value) is not int and type(value) is not str and type(value) is not Fraction:
        raise TypeError("expected int, rational string, or Fraction")
    return Fraction(value)


def affine_inverse(y: object, *, slope: object, intercept: object) -> Result:
    target, a, b = map(rational, (y, slope, intercept))
    if a == 0:
        return {"kind": "all" if target == b else "none"}
    return {"kind": "unique", "x": (target-b)/a}


def profit(quantity: object, *, price: object, unit_cost: object, fixed_cost: object) -> Fraction:
    n, p, v, f = map(rational, (quantity, price, unit_cost, fixed_cost))
    if n < 0 or min(p, v, f) < 0:
        raise ValueError("quantity, price and costs must be nonnegative")
    return (p-v)*n-f


def quantity_from_profit(target: object, *, price: object, unit_cost: object, fixed_cost: object,
                         whole_units: object = True) -> Result:
    if type(whole_units) is not bool:
        raise TypeError("whole_units must be a Boolean")
    t, p, v, f = map(rational, (target, price, unit_cost, fixed_cost))
    if min(p, v, f) < 0:
        raise ValueError("price and costs must be nonnegative")
    result = affine_inverse(t, slope=p-v, intercept=-f)
    if result["kind"] != "unique":
        return result
    n = result["x"]
    if n < 0:
        return {"kind": "outside_domain", "algebraic_quantity": n}
    if whole_units and n.denominator != 1:
        return {"kind": "not_in_range", "algebraic_quantity": n}
    if profit(n, price=p, unit_cost=v, fixed_cost=f) != t:
        raise ArithmeticError("quantity failed forward substitution")
    return {"kind": "unique", "quantity": n}


def present_value(future_cash_flow: object, rate: object) -> Fraction:
    c, r = map(rational, (future_cash_flow, rate))
    if c <= 0 or r <= -1:
        raise ValueError("require future cash flow > 0 and rate > -1")
    return c/(1+r)


def rate_from_present_value(future_cash_flow: object, pv: object) -> Fraction:
    c, v = map(rational, (future_cash_flow, pv))
    if c <= 0 or v <= 0:
        raise ValueError("require future cash flow > 0 and present value > 0")
    r = c/v-1
    if present_value(c, r) != v:
        raise ArithmeticError("rate failed forward substitution")
    return r


def restricted_square(x: object) -> Fraction:
    value = rational(x)
    if value < 0:
        raise ValueError("restricted square domain is x >= 0")
    return value*value


def inverse_restricted_square(y: object) -> Result:
    """Exact inverse on rational perfect squares; not a general sqrt."""
    value = rational(y)
    if value < 0:
        raise ValueError("square range is nonnegative")
    n, d = isqrt(value.numerator), isqrt(value.denominator)
    if n*n != value.numerator or d*d != value.denominator:
        return {"kind": "irrational_or_unrepresented", "input": value}
    return {"kind": "unique", "x": Fraction(n, d)}


def main() -> None:
    print("Quantity for profit 80:",
          quantity_from_profit(80, price=20, unit_cost=10, fixed_cost=100))
    print("Rate recovered:", rate_from_present_value(110, 100))
    print("Restricted square inverse:", inverse_restricted_square("9/4"))


if __name__ == "__main__":
    main()
