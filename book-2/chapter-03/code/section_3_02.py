"""Section 3.2: exact graph coordinates and financial interpretation."""
from fractions import Fraction


Row = tuple[int, Fraction, Fraction, Fraction]


def rational(value: object) -> Fraction:
    if type(value) is not int and type(value) is not str and type(value) is not Fraction:
        raise TypeError("use integer, rational string, or Fraction")
    return Fraction(value)


def parameters(price: object, unit_cost: object, fixed_cost: object) -> tuple[Fraction, Fraction, Fraction]:
    p, v, f = map(rational, (price, unit_cost, fixed_cost))
    if min(p, v, f) < 0:
        raise ValueError("price and costs must be nonnegative")
    return p, v, f


def coordinates(price: object, unit_cost: object, fixed_cost: object, capacity: object) -> tuple[Row, ...]:
    p, v, f = parameters(price, unit_cost, fixed_cost)
    n = rational(capacity)
    if n < 0 or n.denominator != 1:
        raise ValueError("capacity must be a nonnegative whole number")
    return tuple((q, p*q, f+v*q, (p-v)*q-f) for q in range(int(n)+1))


def break_even(price: object, unit_cost: object, fixed_cost: object) -> tuple[str, Fraction | None]:
    """Classify roots on nonnegative real quantities without a capacity limit."""
    p, v, f = parameters(price, unit_cost, fixed_cost)
    m = p-v
    if m == 0:
        return ("all" if f == 0 else "none", None)
    quantity = f/m
    if quantity < 0:
        return ("outside_domain", quantity)
    return ("unique", quantity)


def whole_break_even(price: object, unit_cost: object, fixed_cost: object,
                     capacity: object) -> tuple[int, ...]:
    """List all exact intersections on the small finite graph, in item order."""
    return tuple(n for n, revenue, cost, _ in coordinates(price, unit_cost, fixed_cost, capacity)
                 if revenue == cost)


def point(pair: object) -> tuple[Fraction, Fraction]:
    if not isinstance(pair, (list, tuple)):
        raise TypeError("a point must be a tuple or list")
    if len(pair) != 2:
        raise ValueError("a point must have exactly two coordinates")
    return rational(pair[0]), rational(pair[1])


def slope_between(point_a: object, point_b: object) -> Fraction:
    x1, y1 = point(point_a)
    x2, y2 = point(point_b)
    if x1 == x2:
        raise ValueError("slope requires distinct horizontal coordinates")
    return (y2-y1)/(x2-x1)


def render_ascii(price: object, unit_cost: object, fixed_cost: object, capacity: object) -> str:
    """Tabular graph coordinates: no plotting dependency or interpolated points."""
    rows = coordinates(price, unit_cost, fixed_cost, capacity)
    lines = ["q | revenue | cost | profit", "---|---------|------|-------"]
    lines += [f"{q} | {r} | {c} | {profit}" for q, r, c, profit in rows]
    return "\n".join(lines)


def main() -> None:
    print(render_ascii(25, 15, 40, 6))
    print("Break-even quantity:", break_even(25, 15, 40))
    print("Profit slope:", slope_between((0, -40), (4, 0)))


if __name__ == "__main__":
    main()
