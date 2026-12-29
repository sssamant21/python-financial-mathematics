"""Exact two-equation systems and synthetic one-period allocation."""

from fractions import Fraction
from collections.abc import Iterable, Mapping, Set
from itertools import islice
from typing import Literal, NotRequired, TypedDict

Pair = tuple[Fraction, Fraction]
Row = tuple[Fraction, Fraction, Fraction]


class SystemResult(TypedDict):
    kind: Literal["none", "unique", "line", "all_pairs"]
    point: NotRequired[Pair]
    base: NotRequired[Pair]
    direction: NotRequired[Pair]


class AllocationResult(TypedDict):
    algebraic: SystemResult
    feasible: Literal["empty", "unique", "segment"]
    point: NotRequired[Pair]
    residuals: NotRequired[Pair]
    x_interval: NotRequired[Pair]
    y_rule: NotRequired[str]


def rational(value: object) -> Fraction:
    if (
        type(value) is not int
        and type(value) is not str
        and type(value) is not Fraction
    ):
        raise TypeError("use int, rational string, or Fraction")
    return Fraction(value)


def entries(values: object, size: int) -> tuple[Fraction, ...]:
    if isinstance(
        values, (str, bytes, bytearray, memoryview, Mapping, Set)
    ) or not isinstance(values, Iterable):
        raise TypeError("use an ordered iterable of numeric entries")
    items = tuple(islice(values, size + 1))
    if len(items) != size:
        raise ValueError(f"expected exactly {size} entries")
    return tuple(rational(item) for item in items)


def row(values: object) -> Row:
    a, b, c = entries(values, 3)
    return a, b, c


def residuals(first: object, second: object, point: object) -> Pair:
    a, b, c = row(first)
    d, e, f = row(second)
    x, y = entries(point, 2)
    return a * x + b * y - c, d * x + e * y - f


def solve_system(first: object, second: object) -> SystemResult:
    a, b, c = row(first)
    d, e, f = row(second)
    determinant = a * e - d * b
    if determinant:
        point = ((c * e - f * b) / determinant, (a * f - d * c) / determinant)
        return {"kind": "unique", "point": point}
    if (a == b == 0 and c != 0) or (d == e == 0 and f != 0):
        return {"kind": "none"}
    if a == b == d == e == 0:
        return {"kind": "all_pairs"}
    if a == b == 0:
        a, b, c, d, e, f = d, e, f, a, b, c
    if a * f != d * c or b * f != e * c:
        return {"kind": "none"}
    zero = Fraction(0)
    base = (zero, c / b) if b else (c / a, zero)
    return {"kind": "line", "base": base, "direction": (b, -a)}


def allocation(
    *, budget: object, rate_one: object, rate_two: object, interest: object
) -> AllocationResult:
    total, r1, r2, target = map(rational, (budget, rate_one, rate_two, interest))
    if total < 0:
        raise ValueError("nonnegative allocation requires budget >= 0")
    first, second = (1, 1, total), (r1, r2, target)
    algebraic = solve_system(first, second)
    if algebraic["kind"] == "unique":
        point = algebraic["point"]
        errors = residuals(first, second, point)
        if min(point) < 0:
            return {"algebraic": algebraic, "feasible": "empty", "residuals": errors}
        return {
            "algebraic": algebraic,
            "feasible": "unique",
            "point": point,
            "residuals": errors,
        }
    if algebraic["kind"] == "none":
        return {"algebraic": algebraic, "feasible": "empty"}
    # The nonzero budget row means the remaining case is a line.
    if total == 0:
        return {
            "algebraic": algebraic,
            "feasible": "unique",
            "point": (Fraction(0), Fraction(0)),
            "residuals": residuals(first, second, (0, 0)),
        }
    return {
        "algebraic": algebraic,
        "feasible": "segment",
        "x_interval": (Fraction(0), total),
        "y_rule": "budget - x",
    }


def show(point: Pair) -> str:
    return "(" + ", ".join(str(value) for value in point) + ")"


def main() -> None:
    unique = solve_system((1, 1, 10), (2, -1, 2))
    print("Unique pair:", show(unique["point"]))
    line = solve_system((1, 1, 10), (2, 2, 20))
    print("Line: base", show(line["base"]), "direction", show(line["direction"]))
    print("Contradictory:", solve_system((1, 1, 10), (2, 2, 21))["kind"])
    print("Zero equations:", solve_system((0, 0, 0), (0, 0, 0))["kind"])
    for target in (52, 70):
        result = allocation(
            budget=1000, rate_one=".04", rate_two=".06", interest=target
        )
        print(
            f"Interest {target}: {show(result['algebraic']['point'])}; "
            f"feasible={result['feasible']}; "
            f"residuals={show(result['residuals'])}"
        )
    equal = allocation(budget=1000, rate_one=".05", rate_two=".05", interest=50)
    lo, hi = equal["x_interval"]
    print(
        "Equal rates: feasible="
        + equal["feasible"]
        + f"; x in [{lo}, {hi}]; y = budget - x"
    )
    zero = allocation(budget=0, rate_one=".05", rate_two=".05", interest=0)
    print(
        "Zero budget: algebraic="
        + zero["algebraic"]["kind"]
        + "; feasible="
        + zero["feasible"]
        + "; point="
        + show(zero["point"])
    )


if __name__ == "__main__":
    main()
