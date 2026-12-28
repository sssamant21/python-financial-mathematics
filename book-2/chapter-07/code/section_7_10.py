"""Section 7.10: chapter review financial mathematics assessment."""
import math

from collections.abc import Callable
from decimal import Context, localcontext

from section_7_01 import annuity_factor as annuity_factor
from section_7_02 import finite as finite
import section_7_05 as compounding
from section_7_06 import discount_relative_change
from section_7_07 import bisection as solve, bond_yield_residual, project_profit


def discrete_future_value(principal: float, nominal_rate: float,
                          periods_per_year: int, years: float) -> float:
    p = finite(principal, "principal")
    with localcontext(Context(prec=80)):
        exponent, _ = compounding._periodic(nominal_rate, periods_per_year, years)
        return compounding._scaled_exp(exponent, p)


def continuous_future_value(principal: float, rate: float, years: float) -> float:
    return compounding.present_value(principal, -finite(rate, "rate"), years)


def continuous_present_value(payment: float, rate: float, years: float) -> float:
    return compounding.present_value(payment, rate, years)


def effective_from_continuous(rate: float) -> float:
    return compounding.effective_from_continuous(rate)


def continuous_from_effective(rate: float) -> float:
    return compounding.continuous_from_effective(rate)


def log_return(start: float, end: float) -> float:
    a, b = finite(start, "start"), finite(end, "end")
    if a <= 0 or b <= 0:
        raise ValueError("prices must be positive")
    if abs(b-a) <= a/2:
        return math.log1p((b-a)/a)
    ratio = b/a
    if 1e-300 <= ratio < math.inf:
        return math.log(ratio)
    return math.log(b) - math.log(a)


def bond_residual(yield_rate: float) -> float:
    return bond_yield_residual(yield_rate, (60, 1060), 1000)


def bisection(function: Callable[[float], float], left: float, right: float,
              tolerance: float = 1e-10, max_iterations: int = 200
              ) -> tuple[float, tuple[float, float], int]:
    return solve(function, left, right, tolerance=tolerance, max_iterations=max_iterations)


if __name__ == "__main__":
    print("Annual accumulation:", discrete_future_value(2500, 0.06, 1, 3))
    print("Continuous accumulation:", continuous_future_value(2500, 0.06, 3))
    print("Effective 5% continuous:", effective_from_continuous(0.05))
    print("Continuous equivalent of 8% effective:", continuous_from_effective(0.08))
    print("PV of 10000:", continuous_present_value(10000, 0.03, 4))
    print("Log return 100 to 103:", log_return(100, 103))
    print("Zero-rate 10-payment annuity:", annuity_factor(0, 10))
    print("Negative-rate factor:", continuous_future_value(1, -0.01, 2))
    print("Exact relative PV change:", discount_relative_change(0.001, 7))
    print("Break-even units:", bisection(lambda q: project_profit(q, 24, 15, 1800), 100, 300)[0])
    root, bracket, count = bisection(bond_residual, 0, 0.2)
    print("Yield, bracket, iterations, residual:", root, bracket, count, bond_residual(root))
