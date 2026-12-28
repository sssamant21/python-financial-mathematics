"""Section 3.6: monotonicity and exact bounds for finite financial domains."""
from collections.abc import Iterable, Mapping, Set
from fractions import Fraction
from typing import TypedDict


class Summary(TypedDict):
    nondecreasing: bool
    nonincreasing: bool
    strictly_increasing: bool
    strictly_decreasing: bool
    minimum: Fraction
    maximum: Fraction
    argmin: tuple[int, ...]
    argmax: tuple[int, ...]
    differences: tuple[Fraction, ...]


def rational(x: object) -> Fraction:
    if type(x) is not int and type(x) is not str and type(x) is not Fraction:
        raise TypeError("use int, rational string, or Fraction")
    return Fraction(x)


def profit(q: object, price: object, variable_cost: object, fixed_cost: object) -> Fraction:
    n, p, v, f = map(rational, (q, price, variable_cost, fixed_cost))
    if min(n, p, v, f) < 0 or n.denominator != 1:
        raise ValueError("nonnegative price, costs and whole-unit quantity required")
    return (p-v)*n-f


def all_units_revenue(q: object, threshold: object = 10, high_price: object = 12,
                      low_price: object = 10) -> Fraction:
    """Use the second price starting at the threshold, including equality."""
    n, t, before, after = map(rational, (q, threshold, high_price, low_price))
    if min(n, t, before, after) < 0 or n.denominator != 1 or t.denominator != 1:
        raise ValueError("whole-unit quantity/threshold and nonnegative prices required")
    return n * (before if n < t else after)


def analyze(values: Iterable[object]) -> Summary:
    """Analyze a finite iterable in input order. Indices are zero-based positions."""
    if isinstance(values, (str, bytes, bytearray, memoryview, Mapping, Set)):
        raise TypeError("supply ordered observations, not text, binary data, a mapping or a set")
    vals = tuple(rational(v) for v in values)
    if not vals:
        raise ValueError("at least one value required")
    diffs = tuple(b-a for a, b in zip(vals, vals[1:]))
    minimum, maximum = min(vals), max(vals)
    return {
        "nondecreasing": all(d >= 0 for d in diffs),
        "nonincreasing": all(d <= 0 for d in diffs),
        "strictly_increasing": all(d > 0 for d in diffs),
        "strictly_decreasing": all(d < 0 for d in diffs),
        "minimum": minimum,
        "maximum": maximum,
        "argmin": tuple(i for i, v in enumerate(vals) if v == minimum),
        "argmax": tuple(i for i, v in enumerate(vals) if v == maximum),
        "differences": diffs,
    }


def bounded_profit(price: object, variable_cost: object, fixed_cost: object,
                   capacity: object) -> Summary:
    cap = rational(capacity)
    if cap < 0 or cap.denominator != 1:
        raise ValueError("capacity must be a nonnegative integer")
    return analyze(profit(q, price, variable_cost, fixed_cost) for q in range(int(cap)+1))


def main() -> None:
    print("Profit bounds:", bounded_profit(20, 12, 40, 6))
    print("Discount threshold:", analyze(all_units_revenue(q) for q in range(12)))


if __name__ == "__main__":
    main()
