"""Exact quadratic classification and optional Decimal root approximations."""

from decimal import (
    Decimal,
    Context,
    localcontext,
    ROUND_HALF_EVEN,
    InvalidOperation,
    DivisionByZero,
    Overflow,
    Underflow,
)
from fractions import Fraction
from math import isqrt
from typing import Literal, TypedDict


class RootReport(TypedDict):
    kind: Literal["no_real", "repeated", "two_real"]
    discriminant: Fraction
    center: Fraction | None
    spread_squared: Fraction | None
    exact_roots: tuple[Fraction, ...] | None


def rational(value: object) -> Fraction:
    if (
        type(value) is not int
        and type(value) is not str
        and type(value) is not Fraction
    ):
        raise TypeError("use an integer, rational string, or Fraction")
    return Fraction(value)


def rational_sqrt(value: object) -> Fraction | None:
    value_q = rational(value)
    if value_q < 0:
        raise ValueError("square root requires a nonnegative rational")
    numerator, denominator = isqrt(value_q.numerator), isqrt(value_q.denominator)
    if (
        numerator * numerator == value_q.numerator
        and denominator * denominator == value_q.denominator
    ):
        return Fraction(numerator, denominator)
    return None


def solve_quadratic(*, a: object, b: object, c: object) -> RootReport:
    return _solve(rational(a), rational(b), rational(c))


def _solve(a: Fraction, b: Fraction, c: Fraction) -> RootReport:
    if a == 0:
        raise ValueError("a must be nonzero; use linear classification otherwise")
    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        return {
            "kind": "no_real",
            "discriminant": discriminant,
            "center": None,
            "spread_squared": None,
            "exact_roots": (),
        }
    center = -b / (2 * a)
    spread_squared = discriminant / (4 * a * a)
    spread = rational_sqrt(spread_squared)
    roots = (
        None if spread is None else tuple(sorted({center - spread, center + spread}))
    )
    return {
        "kind": "repeated" if discriminant == 0 else "two_real",
        "discriminant": discriminant,
        "center": center,
        "spread_squared": spread_squared,
        "exact_roots": roots,
    }


def approximate_roots(
    *, a: object, b: object, c: object, precision: object = 40
) -> tuple[Decimal, ...]:
    if type(precision) is not int or not 16 <= precision <= 100:
        raise ValueError("precision must be an integer from 16 to 100")
    result = solve_quadratic(a=a, b=b, c=c)

    def decimal_value(value_q: Fraction) -> Decimal:
        return Decimal(value_q.numerator) / Decimal(value_q.denominator)

    with localcontext(
        Context(
            prec=precision + 10,
            rounding=ROUND_HALF_EVEN,
            Emin=-999999,
            Emax=999999,
            flags=[],
            traps=[InvalidOperation, DivisionByZero, Overflow, Underflow],
        )
    ):
        exact = result["exact_roots"]
        if exact is not None:
            values = tuple(decimal_value(root) for root in exact)
        else:
            h, s = result["center"], result["spread_squared"]
            if h is None or s is None:
                raise ArithmeticError("missing radical description")
            center = decimal_value(h)
            spread = decimal_value(s).sqrt()
            # Avoid subtracting nearly equal terms to obtain the small root.
            far = center - spread if center < 0 else center + spread
            other = decimal_value(rational(c) / rational(a)) / far
            values = tuple(sorted((far, other)))
        with localcontext() as output:
            output.prec = precision
            rounded = tuple(+x for x in values)
        if len(rounded) == 2 and rounded[0] == rounded[1]:
            raise ArithmeticError(
                "distinct roots round to the same value at this precision. Increase precision or use solve_quadratic."
            )
        return rounded


def rational_roots(report: RootReport) -> tuple[Fraction, ...]:
    roots = report["exact_roots"]
    if roots is None:
        raise ValueError("irrational roots require the radical description")
    return roots


def main() -> None:
    factored = solve_quadratic(a=1, b=-5, c=6)
    repeated = solve_quadratic(a=1, b=-4, c=4)
    absent = solve_quadratic(a=1, b=0, c=1)
    print("Factored roots:", ", ".join(map(str, rational_roots(factored))))
    print("Repeated root:", ", ".join(map(str, rational_roots(repeated))))
    print("Negative discriminant:", absent["kind"])
    irrational = approximate_roots(a=1, b=0, c=-2)
    print("Irrational root approximations:", ", ".join(f"{x:.6f}" for x in irrational))
    profit = solve_quadratic(a="-0.1", b=10, c=-160)
    print("Break-even quantities:", ", ".join(map(str, rational_roots(profit))))
    growth = solve_quadratic(a=1, b=2, c="-0.21")
    print("Growth rate candidates:", ", ".join(map(str, rational_roots(growth))))
    allowed = [rate for rate in rational_roots(growth) if rate > -1]
    print("Admissible growth rates:", ", ".join(map(str, allowed)))


if __name__ == "__main__":
    main()
