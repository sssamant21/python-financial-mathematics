"""Reference checks for Section 8.7."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_8_07 import (
    finite, circle_upper, circle_slope, break_even_quantity,
    break_even_sensitivity, bond_price, bond_price_derivative,
    yield_price_sensitivity, exposure_slope, centered_difference)

def close(a: float, b: float, rel_tol: float = 1e-7, abs_tol: float = 1e-8) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def direct_price(flows: tuple[int, ...], base: Decimal) -> Decimal:
    return sum((Decimal(c) / base**i for i, c in enumerate(flows, 1)), Decimal(0))

def solve_yield(flows: tuple[int, ...], price: Decimal) -> Decimal:
    # Bracket positive discount bases for this test grid only.
    lo, hi = Decimal("0.01"), Decimal(4)
    assert direct_price(flows, lo) > price > direct_price(flows, hi)
    for _ in range(180):
        mid = (lo + hi) / 2
        if direct_price(flows, mid) > price:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2 - 1

def run() -> None:
    close(circle_upper(3), 4)
    close(circle_slope(3, 4), -0.75)
    for x in (-3, -1, 0, 1, 3):
        y = circle_upper(x)
        close(centered_difference(circle_upper, x), circle_slope(x, y))
    for p in (30, 40, 50, 80):
        q = break_even_quantity(p, 20, 1200)
        close((p-20)*q, 1200)
        close(break_even_sensitivity(p, 20, 1200), -1200/(p-20)**2)
        close(centered_difference(lambda v:break_even_quantity(v, 20, 1200), p),
              break_even_sensitivity(p, 20, 1200))
    close(bond_price((105,), 0.05), 100)
    close(bond_price_derivative((105,), 0.05), -105/1.05**2)
    close(yield_price_sensitivity((105,), 0.05), -0.0105)
    for flows in ((105,), (4, 4, 104), (10, 20, 30, 100)):
        for y in (0, 0.03, 0.1):
            dp = bond_price_derivative(flows, y)
            assert dp < 0
            close(centered_difference(lambda z:bond_price(flows, z), y), dp)
            close(yield_price_sensitivity(flows, y)*dp, 1)
    close(exposure_slope(3, 4, 1, 1), -0.75)
    rejects(ValueError, circle_slope, 5, 0)
    rejects(ValueError, circle_upper, 6, 5)
    rejects(ValueError, break_even_quantity, 20, 20, 1200)
    rejects(ValueError, break_even_quantity, 50, 20, 0)
    rejects(ValueError, bond_price, (105,), -1)
    rejects(ValueError, bond_price, (), 0.05)
    rejects(ValueError, exposure_slope, 1, 0, 1, 1)
    rejects(ValueError, centered_difference, lambda x:x*x, 1, 0)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    with localcontext(Context(prec=80)):
        for payments in ((105,), (4, 4, 104), (10, 20, 30, 100), (1,)*29 + (101,)):
            for rate in (-.75, -.05, 0., .05, .75):
                base = Decimal(1 + rate)
                price = direct_price(payments, base)
                assert bond_price(payments, rate) == float(price)
                bump = price * Decimal("1e-9")
                above = solve_yield(payments, price + bump)
                below = solve_yield(payments, price - bump)
                assert above < base - 1 < below
                close(yield_price_sensitivity(payments, rate),
                      float((above - below)/(2*bump)), 2e-15, 0)
    for gap in range(1, 101):
        assert break_even_quantity(20+gap, 20, 1200) == float(Fraction(1200, gap))
        assert break_even_sensitivity(20+gap, 20, 1200) == float(Fraction(-1200, gap**2))
    for point in range(-4, 5):
        for sign in (-1, 1):
            def branch(z: float) -> float:
                return sign * math.sqrt((50 - 2*z*z)/3)
            close(centered_difference(branch, point), exposure_slope(point, branch(point), 2, 3))
    rejects(ValueError, centered_difference, circle_upper, 5, .001)
    rejects(ValueError, centered_difference, lambda v: break_even_quantity(v, 20, 1200), 21, 1)
    print("PASS: Section 8.7 reference checks")

if __name__ == "__main__":
    run()
