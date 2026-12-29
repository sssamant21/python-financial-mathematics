"""Section 3.9: Financial Function Explorer; standard-library, exact arithmetic."""
from fractions import Fraction
from typing import TypedDict

Row = tuple[int, Fraction, Fraction, Fraction]


class Report(TypedDict):
    rows: tuple[Row, ...]
    minimum_profit: Fraction
    maximum_profit: Fraction
    argmin: tuple[int, ...]
    argmax: tuple[int, ...]
    break_even: tuple[int, ...]
    nonnegative_profit: tuple[int, ...]
    increments: tuple[Fraction, ...]
    nondecreasing: bool
    nonincreasing: bool
    convex_on_grid: bool | None
    concave_on_grid: bool | None


def number(value: object) -> Fraction:
    if type(value) is not int and type(value) is not str and type(value) is not Fraction:
        raise TypeError("use int, rational string, or Fraction")
    try:
        return Fraction(value)
    except ZeroDivisionError as exc:
        raise ValueError("a rational input must have a nonzero denominator") from exc


def whole_nonnegative(value: object, name: str) -> int:
    x = number(value)
    if x < 0 or x.denominator != 1:
        raise ValueError(f"{name} must be a nonnegative whole number")
    return int(x)


def explore(*, price: object, unit_cost: object, fixed_cost: object, capacity: object,
            expansion_after: object = None, expansion_cost: object = 0) -> Report:
    """Explore quantities 0..capacity; optional additional fixed cost after threshold.

    Parameters are nonnegative. expansion_after is an integer quantity threshold:
    additional cost applies only when q > expansion_after.
    Positive expansion cost requires a threshold. Curvature is None for fewer
    than three observations. The full table requires space proportional to capacity.
    """
    p, v, f, extra = map(number, (price, unit_cost, fixed_cost, expansion_cost))
    if min(p, v, f, extra) < 0:
        raise ValueError("prices and costs must be nonnegative")
    cap = whole_nonnegative(capacity, "capacity")
    threshold = None if expansion_after is None else whole_nonnegative(
        expansion_after, "expansion_after")
    if extra > 0 and threshold is None:
        raise ValueError("positive expansion_cost requires expansion_after")
    rows: list[Row] = []
    for quantity in range(cap + 1):
        revenue = p * quantity
        cost = f + v * quantity + (extra if threshold is not None and quantity > threshold else 0)
        rows.append((quantity, revenue, cost, revenue - cost))
    profits = [row[3] for row in rows]
    increments = tuple(profits[i+1] - profits[i] for i in range(cap))
    minimum, maximum = min(profits), max(profits)
    changes = tuple(b-a for a, b in zip(increments, increments[1:]))
    return {
        "rows": tuple(rows),
        "minimum_profit": minimum,
        "maximum_profit": maximum,
        "argmin": tuple(i for i, x in enumerate(profits) if x == minimum),
        "argmax": tuple(i for i, x in enumerate(profits) if x == maximum),
        "break_even": tuple(i for i, x in enumerate(profits) if x == 0),
        "nonnegative_profit": tuple(i for i, x in enumerate(profits) if x >= 0),
        "increments": increments,
        "nondecreasing": all(x >= 0 for x in increments),
        "nonincreasing": all(x <= 0 for x in increments),
        "convex_on_grid": all(d >= 0 for d in changes) if changes else None,
        "concave_on_grid": all(d <= 0 for d in changes) if changes else None
    }


def table(result: Report) -> str:
    lines = ["q | revenue | cost | profit", "---|---------|------|-------"]
    lines.extend(f"{q} | {r} | {c} | {p}" for q, r, c, p in result["rows"])
    return "\n".join(lines)


def main() -> None:
    for label, threshold, extra in (("BASELINE", None, 0), ("CAPACITY EXPANSION", 5, 30)):
        result = explore(price=25, unit_cost=15, fixed_cost=40, capacity=8,
                         expansion_after=threshold, expansion_cost=extra)
        print(label)
        print(table(result))
        print("Break-even:", result["break_even"])
        print("Nonnegative profit:", result["nonnegative_profit"])
        print("Minimum:", result["minimum_profit"], "at", result["argmin"])
        print("Maximum:", result["maximum_profit"], "at", result["argmax"])
        print("Profit increments:", ", ".join(map(str, result["increments"])))
        print("Nondecreasing:", result["nondecreasing"])
        print("Nonincreasing:", result["nonincreasing"])
        print("Convex on grid:", result["convex_on_grid"])
        print("Concave on grid:", result["concave_on_grid"])
        print()


if __name__ == "__main__":
    main()
