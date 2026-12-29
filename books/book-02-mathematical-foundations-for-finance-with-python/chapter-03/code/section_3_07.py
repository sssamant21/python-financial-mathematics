"""Section 3.7: exact convexity and concavity calculations."""
from collections.abc import Iterable, Mapping, Set
from fractions import Fraction
from typing import TypedDict


class Shape(TypedDict):
    convex_on_grid: bool
    concave_on_grid: bool
    strictly_convex_on_grid: bool
    strictly_concave_on_grid: bool
    second_differences: tuple[Fraction, ...]


class Optimum(TypedDict):
    maximum: Fraction
    quantities: tuple[int, ...]


def q(x: object) -> Fraction:
    if type(x) is not int and type(x) is not str and type(x) is not Fraction:
        raise TypeError("use int, rational string, or Fraction")
    return Fraction(x)


def quadratic(x: object, a: object, b: object, c: object) -> Fraction:
    z, leading, linear, constant = map(q, (x, a, b, c))
    return (leading*z + linear)*z + constant


def chord_gap(x: object, y: object, weight: object, a: object,
              b: object, c: object) -> Fraction:
    left, right, t = map(q, (x, y, weight))
    if not 0 <= t <= 1:
        raise ValueError("weight must be in [0,1]")
    chord = t*quadratic(left, a, b, c) + (1-t)*quadratic(right, a, b, c)
    return chord - quadratic(t*left + (1-t)*right, a, b, c)


def ordered(values: Iterable[object]) -> tuple[Fraction, ...]:
    if isinstance(values, (str, bytes, bytearray, memoryview, Mapping, Set)):
        raise TypeError("supply a finite ordered sequence of observations")
    return tuple(q(x) for x in values)


def second_differences(values: Iterable[object], *,
                       inputs: Iterable[object] | None = None) -> tuple[Fraction, ...]:
    """Assume a unit grid unless an explicit increasing uniform grid is supplied."""
    v = ordered(values)
    if len(v) < 3:
        raise ValueError("at least three observations required")
    if inputs is not None:
        grid = ordered(inputs)
        if len(grid) != len(v):
            raise ValueError("provide one input per output")
        step = grid[1] - grid[0]
        if step <= 0 or any(b-a != step for a, b in zip(grid, grid[1:])):
            raise ValueError("inputs must be strictly increasing and equally spaced")
    return tuple(v[i+2] - 2*v[i+1] + v[i] for i in range(len(v)-2))


def discrete_shape(values: Iterable[object], *,
                   inputs: Iterable[object] | None = None) -> Shape:
    d = second_differences(values, inputs=inputs)
    return {
        "convex_on_grid": all(x >= 0 for x in d),
        "concave_on_grid": all(x <= 0 for x in d),
        "strictly_convex_on_grid": all(x > 0 for x in d),
        "strictly_concave_on_grid": all(x < 0 for x in d),
        "second_differences": d,
    }


def whole_units(value: object) -> int:
    n = q(value)
    if n < 0 or n.denominator != 1:
        raise ValueError("nonnegative whole units required")
    return int(n)


def total_cost(units: object) -> Fraction:
    return quadratic(whole_units(units), 2, 5, 40)


def profit(units: object) -> Fraction:
    n = whole_units(units)
    return 25*n - total_cost(n)


def best_integer_profit(capacity: object) -> Optimum:
    """Only for this model, profit is 10 minus twice the squared distance to 5."""
    optimum = min(whole_units(capacity), 5)
    return {"maximum": profit(optimum), "quantities": (optimum,)}


if __name__ == "__main__":
    print("Cost:", discrete_shape(total_cost(i) for i in range(9)))
    print("Profit:", discrete_shape(profit(i) for i in range(9)))
    print("Optimum:", best_integer_profit(12))
