"""Chapter 03 Section 3.1: exact function domain and range examples."""
from fractions import Fraction


def q(value: object) -> Fraction:
    if type(value) is not int and type(value) is not str and type(value) is not Fraction:
        raise TypeError("expected integer, rational string, or Fraction")
    return Fraction(value)


def profit(quantity: object, *, price: object, unit_cost: object,
           fixed_cost: object, whole_units: object = True) -> Fraction:
    if type(whole_units) is not bool:
        raise TypeError("whole_units must be a Boolean")
    n, p, v, f = map(q, (quantity, price, unit_cost, fixed_cost))
    if n < 0 or p < 0 or v < 0 or f < 0:
        raise ValueError("quantity, price and costs must be nonnegative")
    if whole_units and n.denominator != 1:
        raise ValueError("quantity must be a whole number of items")
    return (p-v)*n-f


def discounted_value(cash_flow: object, rate: object) -> Fraction:
    c, r = q(cash_flow), q(rate)
    if r <= -1:
        raise ValueError("gross return factor must be positive: rate > -1")
    return c/(1+r)


def attainable_profits(*, price: object, unit_cost: object, fixed_cost: object,
                       capacity: object) -> tuple[Fraction, ...]:
    """Distinct profits in order of first occurrence as quantity increases."""
    cap = q(capacity)
    if cap < 0 or cap.denominator != 1:
        raise ValueError("capacity must be a nonnegative integer")
    first = profit(0, price=price, unit_cost=unit_cost, fixed_cost=fixed_cost)
    step = q(price) - q(unit_cost)
    if step == 0:
        return (first,)
    return tuple(first + step*n for n in range(int(cap)+1))


def classify_profit_range(*, price: object, unit_cost: object,
                          fixed_cost: object) -> dict[str, str | Fraction]:
    p, v, f = map(q, (price, unit_cost, fixed_cost))
    if min(p, v, f) < 0:
        raise ValueError("prices and costs must be nonnegative")
    margin = p-v
    if margin > 0:
        return {"kind": "discrete_increasing", "first": -f, "step": margin}
    if margin == 0:
        return {"kind": "singleton", "value": -f}
    return {"kind": "discrete_decreasing", "first": -f, "step": margin}


def main() -> None:
    print("Profit at 12 units:", profit(12, price=20, unit_cost=8, fixed_cost=60))
    print("Capacity-limited range:", attainable_profits(
        price=20, unit_cost=8, fixed_cost=60, capacity=4))
    print("Discounted value:", discounted_value(110, "0.10"))
    print("Unbounded-quantity range structure:",
          classify_profit_range(price=20, unit_cost=8, fixed_cost=60))


if __name__ == "__main__":
    main()
