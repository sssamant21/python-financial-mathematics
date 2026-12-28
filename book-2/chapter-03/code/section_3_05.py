"""Section 3.5: exact piecewise fee and threshold models."""
from fractions import Fraction


def rational(value: object) -> Fraction:
    if type(value) is not int and type(value) is not str and type(value) is not Fraction:
        raise TypeError("use int, rational string, or Fraction")
    return Fraction(value)


def nonnegative(value: object) -> Fraction:
    amount = rational(value)
    if amount < 0:
        raise ValueError("input must be nonnegative")
    return amount


def whole_quantity(value: object) -> int:
    n = nonnegative(value)
    if n.denominator != 1:
        raise ValueError("quantity must be a whole number")
    return int(n)


def flat_tier_fee(amount: object) -> Fraction:
    """Charge the lower fee even at zero, as specified in Example A."""
    return Fraction(2) if nonnegative(amount) <= 100 else Fraction(5)


def marginal_tier_fee(amount: object) -> Fraction:
    """Charge 1% on the first 100 and 2% on the excess."""
    a = nonnegative(amount)
    if a <= 100:
        return a / 100
    return 1 + (a - 100) / 50


def unit_price(quantity: object) -> Fraction:
    """The lower price applies to every item starting at ten items."""
    return Fraction(12) if whole_quantity(quantity) < 10 else Fraction(10)


def volume_revenue(quantity: object) -> Fraction:
    n = whole_quantity(quantity)
    return unit_price(n) * n


def step_fixed_cost(quantity: object) -> Fraction:
    """Expansion raises total fixed cost to 70 starting at eleven items."""
    return Fraction(40) if whole_quantity(quantity) <= 10 else Fraction(70)


def step_profit(quantity: object, *, price: object = 12,
                variable_cost: object = 5) -> Fraction:
    """Use a constant selling price, independent of the volume discount."""
    n = whole_quantity(quantity)
    p, v = nonnegative(price), nonnegative(variable_cost)
    return (p - v) * n - step_fixed_cost(n)


def main() -> None:
    print("Examples A and B | Alternative fee schedules")
    for amount in ("99.99", "100", "100.01"):
        print("Amount", amount, "flat fee", flat_tier_fee(amount),
              "marginal fee", marginal_tier_fee(amount))
    print("Example C | Volume discount")
    for units in (9, 10, 11):
        print("Units", units, "revenue", volume_revenue(units))
    print("Example D | Constant price 12, variable cost 5")
    for units in (9, 10, 11, 12):
        print("Units", units, "fixed cost", step_fixed_cost(units),
              "profit", step_profit(units))


if __name__ == "__main__":
    main()
