"""Independent acceptance checks for Chapter 08, Section 8.10."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from section_8_05 import accumulation_time_derivative
from section_8_06 import cash_flow_rate_derivatives
from section_8_09 import compare_derivatives

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_8_10 import (
    finite, profit, marginal_profit, present_value, pv_rate_derivatives,
    pv_rate_shock, log_return, break_even_quantity, break_even_derivative,
    bond_yield_from_price, bond_yield_price_derivative, centered_first,
    centered_second, chapter_report)

def close(actual: float, expected: float, rel_tol: float = 1e-8, abs_tol: float = 1e-8) -> None:
    assert math.isclose(actual, expected, rel_tol=rel_tol, abs_tol=abs_tol), (actual, expected)

def rejects(exc: type[Exception], function: Callable[..., object], *args: object) -> None:
    try:
        function(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def run() -> None:
    close(marginal_profit(125), 0)
    assert profit(125) > profit(100)
    assert profit(125) > profit(150)
    pv, first, second = pv_rate_derivatives(10000, 0.04, 5)
    close(pv, 10000*math.exp(-0.2))
    close(first, -5*pv)
    close(second, 25*pv)
    shock = pv_rate_shock(10000, 0.04, 5, 0.001)
    close(shock["first_order"], -0.005*pv)
    close(shock["second_order"], (-0.005+0.5*0.005**2)*pv)
    close(shock["exact"], pv*math.expm1(-0.005))
    assert abs(shock["second_order"]-shock["exact"]) < abs(shock["first_order"]-shock["exact"])
    close(log_return(80, 84), math.log(1.05))
    close(break_even_quantity(45, 15, 900), 30)
    close(break_even_derivative(45, 15, 900), -1)
    close(bond_yield_from_price(110, 100), 0.1)
    close(bond_yield_price_derivative(110, 100), -0.011)
    close(centered_first(lambda x:x**3, 2, 0.1), 12.01)
    close(centered_second(lambda x:x*x, 2, 0.1), 2)
    def f(z: float) -> float:
        return present_value(10000, z, 5)
    for r in (-0.01, 0, 0.04, 0.1):
        _, d1, d2 = pv_rate_derivatives(10000, r, 5)
        close(centered_first(f, r, 1e-4), d1, rel_tol=1e-7)
        # The central second-difference truncation error is approximately
        # (5*h)**2/12 relative for this exponential; h=2e-4 keeps it below 1e-6.
        close(centered_second(f, r, 2e-4), d2, rel_tol=1e-6)
    assert {"pv", "pv_rate_first", "pv_rate_second", "pv_shock_10bp"} <= chapter_report().keys()
    rejects(ValueError, profit, 201)
    rejects(ValueError, present_value, -1, 0.04, 5)
    rejects(ValueError, log_return, 0, 84)
    rejects(ValueError, break_even_quantity, 15, 15, 900)
    rejects(ValueError, bond_yield_from_price, 110, 0)
    rejects(ValueError, centered_first, lambda x:x*x, 2, 0)
    rejects(ValueError, centered_second, lambda x:x*x, 2, 1e-20)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    for q in range(201):
        close(profit(q), float(2525 - Fraction((q-125)**2, 5)), 1e-13, 1e-12)
        close(marginal_profit(q), float(Fraction(2*(125-q), 5)), 1e-13, 1e-13)
    with localcontext(Context(prec=90)):
        growth = Decimal("0.18").exp()
        close(accumulation_time_derivative(2500, .06, 3), float(150*growth), 1e-15, 0)
        assert format(150*growth, ".4f") == "179.5826"
        for rate in (-.05, 0., .04, .15):
            discount = (-Decimal(rate)).exp()
            flows = [(100, 1), (200, 2), (300, 3)]
            values = cash_flow_rate_derivatives(flows, rate)
            for order, actual in enumerate(values):
                expected = sum(c*(-t)**order * discount**t for c, t in flows)
                close(actual, float(expected), 1e-15, 0)
            assert values[1] < 0 < values[2]
        base = 10000 / Decimal("0.2").exp()
        change = 10000 / Decimal("0.205").exp() - base
        close(shock["exact"], float(change), 1e-15, 0)
    # Exercise 24, five years at 4% with a payment increasing by 100 per unit rate.
    def variable_payment(rate: float) -> float:
        return present_value(10000 + 100*(rate-.04), rate, 5)
    close(centered_first(variable_payment, .04, 1e-5), first + 100*math.exp(-.2), 1e-9, 0)
    # Exercise 25, fixed payment and a predetermined tolerance for each step.
    for step, accepted in ((.01, False), (.001, True), (.0001, True)):
        report = compare_derivatives(f, lambda z:-50000*math.exp(-5*z), .04, step)
        row = report["first_derivatives"]["centered"]
        assert row["estimate"] == centered_first(f, .04, step)
        assert row["pass"] is accepted
    print("PASS: Section 8.10 Chapter 08 acceptance checks")

if __name__ == "__main__":
    run()
