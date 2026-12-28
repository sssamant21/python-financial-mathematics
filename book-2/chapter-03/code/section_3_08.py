"""Section 3.8: contracts for exact financial functions."""
from fractions import Fraction


def rational(value: object) -> Fraction:
    """Reject unsupported types with TypeError and invalid fractions with ValueError."""
    if type(value) is not int and type(value) is not str and type(value) is not Fraction:
        raise TypeError("expected int, rational string, or Fraction")
    try:
        return Fraction(value)
    except ZeroDivisionError as exc:
        raise ValueError("a rational input must have a nonzero denominator") from exc


def present_value(cash_flow: object, rate: object) -> Fraction:
    """Discount a nonnegative receipt one period, with rate > -1 and 1/10 meaning 10%."""
    c, r = rational(cash_flow), rational(rate)
    if c < 0 or r <= -1:
        raise ValueError("require cash_flow >= 0 and rate > -1")
    return c / (1 + r)


def profit(quantity: object, *, price: object, variable_cost: object,
           fixed_cost: object) -> Fraction:
    """Return signed profit in currency for whole units and nonnegative inputs."""
    n, p, v, f = map(rational, (quantity, price, variable_cost, fixed_cost))
    if n < 0 or n.denominator != 1:
        raise ValueError("quantity must be a nonnegative integer")
    if min(p, v, f) < 0:
        raise ValueError("price and costs must be nonnegative")
    return (p - v) * n - f


if __name__ == "__main__":
    print("PV:", present_value(110, "1/10"))
    print("Profit:", profit(4, price=25, variable_cost=15, fixed_cost=40))
