"""Section 3.3: exact composition of financial functions."""
from fractions import Fraction
from typing import Callable, TypeVar

A = TypeVar("A")
B = TypeVar("B")
C = TypeVar("C")


def q(value: object) -> Fraction:
    if type(value) is not int and type(value) is not str and type(value) is not Fraction:
        raise TypeError("use int, rational string, or Fraction")
    return Fraction(value)


def gross_after_fee(gross: object, fee: object) -> Fraction:
    g, f = q(gross), q(fee)
    if g < 0 or f < 0 or f > g:
        raise ValueError("require gross >= fee >= 0")
    return g - f


def discount(cash_flow: object, rate: object) -> Fraction:
    amount, r = q(cash_flow), q(rate)
    if r <= -1:
        raise ValueError("discount rate must be greater than -1")
    return amount / (1 + r)


def net_present_value(gross: object, fee: object, rate: object) -> Fraction:
    """discount(gross_after_fee(gross, fee), rate)."""
    return discount(gross_after_fee(gross, fee), rate)


def discounted_gross_minus_fee(gross: object, fee: object, rate: object) -> Fraction:
    """A different order: discount(gross, rate) minus fee paid now."""
    g, f = q(gross), q(fee)
    if g < 0 or f < 0:
        raise ValueError("gross and upfront fee must both be nonnegative")
    return discount(g, rate) - f


def compose(f: Callable[[B], C], g: Callable[[A], B]) -> Callable[[A], C]:
    """Return f∘g; function contracts remain the responsibility of f and g."""
    return lambda x: f(g(x))


def affine(a: object, b: object) -> Callable[[object], Fraction]:
    slope, intercept = q(a), q(b)
    return lambda x: slope * q(x) + intercept


def main() -> None:
    print("Net then discount:", net_present_value(110, 10, "0.10"))
    print("Discount gross then subtract current fee:",
          discounted_gross_minus_fee(110, 10, "0.10"))
    f, g = affine(2, 3), affine(4, 5)
    print("f(g(1)):", compose(f, g)(1))
    print("g(f(1)):", compose(g, f)(1))


if __name__ == "__main__":
    main()
