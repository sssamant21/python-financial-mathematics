"""Section 7.9: boundary and continuity investigation capstone."""
import math
from dataclasses import dataclass

from collections.abc import Callable
from section_7_01 import annuity_factor, direct_factor
from section_7_02 import finite as finite, threshold_fee as threshold_fee
from section_7_03 import reciprocal as vertical_sample
from section_7_07 import bisection as solve, bond_yield_residual

__all__ = ["finite", "threshold_fee", "vertical_sample", "removable_raw",
           "removable_extension", "annuity_accumulation", "annuity_sum_reference",
           "bond_residual", "RootResult", "bisection"]


def removable_raw(x: float) -> float:
    """Deliberately naive expression for the cancellation experiment."""
    x = finite(x, "x")
    if x == 3:
        raise ValueError("undefined at x=3")
    result = (x*x-9)/(x-3)
    if not math.isfinite(result):
        raise OverflowError("raw numerator overflowed, use the extension")
    return result


def removable_extension(x: float) -> float:
    return finite(x, "x")+3


def annuity_accumulation(rate: float, periods: int) -> float:
    return annuity_factor(rate, periods)


def annuity_sum_reference(rate: float, periods: int) -> float:
    return direct_factor(rate, periods)


def bond_residual(yield_rate: float) -> float:
    return bond_yield_residual(yield_rate, (50, 1050), 1000)


@dataclass(frozen=True)
class RootResult:
    estimate: float
    left: float
    right: float
    residual: float
    iterations: int
    tolerance: float = 1e-10


def bisection(function: Callable[[float], float], left: float, right: float,
              tolerance: float = 1e-10, max_iterations: int = 200) -> RootResult:
    """Caller establishes continuity and supplies a deterministic function."""
    estimate, (a, b), count = solve(function, left, right, tolerance=tolerance,
                                    max_iterations=max_iterations)
    residual = finite(function(estimate), "f(estimate)")
    return RootResult(estimate, a, b, residual, count, tolerance)


if __name__ == "__main__":
    print("Case A: extension at 3 =", removable_extension(3))
    near = math.nextafter(3, math.inf)
    print("Case A: input, raw, extension =", near, removable_raw(near), removable_extension(near))
    print("Case B: threshold fees =", [threshold_fee(x) for x in (999.99, 1000, 1000.01)])
    for offset in (0.1, 0.01, 0.001):
        print("Case C:", offset, vertical_sample(2-offset), vertical_sample(2+offset))
    for rate in (-0.01, 0, 1e-10, 0.05):
        print("Case D:", rate, annuity_accumulation(rate, 12), annuity_sum_reference(rate, 12))
    print("Case E:", bisection(bond_residual, 0, 0.1))
