"""Exact algebraic scaling and validation, using rational arithmetic."""

from collections.abc import Iterable, Mapping, Set
from fractions import Fraction
from itertools import islice
from typing import Literal

Row = tuple[Fraction, Fraction, Fraction]


def q(value: object) -> Fraction:
    if (
        type(value) is not int
        and type(value) is not str
        and type(value) is not Fraction
    ):
        raise TypeError("use int, rational string, or Fraction")
    return Fraction(value)


def equation(a: object, b: object, c: object) -> Row:
    """Represent ax + by = c."""
    return (q(a), q(b), q(c))


def checked_row(row: object) -> Row:
    if isinstance(
        row, (str, bytes, bytearray, memoryview, Mapping, Set)
    ) or not isinstance(row, Iterable):
        raise TypeError("use an ordered iterable of coefficients")
    entries = tuple(islice(row, 4))
    if len(entries) != 3:
        raise ValueError("expected three entries for ax + by = c")
    return equation(*entries)


def scale(row: object, factor: object) -> Row:
    """Multiply both sides of an equation by a nonzero rational."""
    k = q(factor)
    if k == 0:
        raise ValueError("use a nonzero scale factor")
    a, b, c = checked_row(row)
    return k * a, k * b, k * c


def residual(row: object, x: object, y: object) -> Fraction:
    a, b, c = checked_row(row)
    return a * q(x) + b * q(y) - c


def normalized_residual(row: object, x: object, y: object) -> Fraction:
    """Relative residual of one equation, between zero and one."""
    a, b, c = checked_row(row)
    ax, by = a * q(x), b * q(y)
    denominator = abs(ax) + abs(by) + abs(c)
    return abs(ax + by - c) / denominator if denominator else Fraction(0)


def solve_one(
    a: object, b: object
) -> tuple[Literal["unique", "all", "none"], Fraction | None]:
    """Solve ax=b exactly, including degenerate cases."""
    coefficient, target = q(a), q(b)
    if coefficient:
        return ("unique", target / coefficient)
    return ("all", None) if target == 0 else ("none", None)


def cash_flow_balance(
    price: object, quantity: object, fee: object, revenue: object
) -> Fraction:
    """Signed residual in currency units for the proposed net revenue."""
    return q(price) * q(quantity) - q(fee) - q(revenue)


def main() -> None:
    row = equation(2, 3, 13)
    point = (2, 3)
    print("Original residual:", residual(row, *point))
    print("Scaled residual:", residual(scale(row, "1/1000"), *point))
    print("Normalized residual:", normalized_residual(row, *point))
    print(
        "At (0, 0), raw residuals:",
        residual(row, 0, 0),
        residual(scale(row, "1/1000"), 0, 0),
    )
    print(
        "At (0, 0), normalized residuals:",
        normalized_residual(row, 0, 0),
        normalized_residual(scale(row, "1/1000"), 0, 0),
    )
    print("Solve 4x=20:", solve_one(4, 20))
    print("Solve 0x=0:", solve_one(0, 0)[0])
    print("Cash-flow residual:", cash_flow_balance(12, 100, 50, 1150))


if __name__ == "__main__":
    main()
