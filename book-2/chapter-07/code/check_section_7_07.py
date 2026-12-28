"""Reference checks for Section 7.7."""
import math
from collections.abc import Callable
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_7_07 import finite, bisection, project_profit, bond_yield_residual

def close(a: float, b: float, abs_tol: float = 1e-8) -> None:
    assert math.isclose(a, b, rel_tol=1e-10, abs_tol=abs_tol), (a, b)

def rejects(error: type[Exception], function: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        function(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def run() -> None:
    root, bracket, count = bisection(lambda x: x*x-2, 1, 2)
    close(root, math.sqrt(2))
    assert bracket[0] <= math.sqrt(2) <= bracket[1]
    assert count > 0 and bracket[1]-bracket[0] <= 2e-10
    root, bracket, count = bisection(lambda x: x-1, 1, 3)
    assert (root, bracket, count) == (1, (1, 1), 0)
    root, bracket, count = bisection(lambda x: x-3, 1, 3)
    assert (root, bracket, count) == (3, (3, 3), 0)
    root, bracket, count = bisection(lambda x: x-1.5, 1, 2)
    close(root, 1.5)
    close(project_profit(125), 0)
    close(project_profit(100), -200)
    close(project_profit(200), 600)
    root, bracket, count = bisection(project_profit, 100, 200)
    close(root, 125)
    def residual(y: float) -> float:
        return bond_yield_residual(y, (50, 1050), 1000)
    close(residual(0.05), 0)
    assert residual(0) > 0 and residual(0.1) < 0
    root, bracket, count = bisection(residual, 0, 0.1)
    close(root, 0.05)
    rejects(ValueError, bisection, lambda x: x*x+1, -1, 1)
    rejects(ValueError, bisection, lambda x: x, 2, 1)
    rejects(ValueError, bisection, lambda x: x, -1, 1, tolerance=0)
    rejects(ValueError, bisection, lambda x: x, -1, 1, max_iterations=0)
    rejects(RuntimeError, bisection, lambda x: x*x-2, 1, 2, tolerance=1e-20, max_iterations=1)
    rejects(ValueError, bond_yield_residual, -1, (50, 1050), 1000)
    rejects(ValueError, bond_yield_residual, 0.05, (), 1000)
    rejects(ValueError, bond_yield_residual, 0.05, (50, -10), 1000)
    rejects(ValueError, bond_yield_residual, 0.05, (50, 1050), 0)
    rejects(ValueError, project_profit, -1)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    assert bond_yield_residual(1e-17, (1,), 1) < 0
    assert bond_yield_residual(1e200, (1, 1), 1) == -1
    rejects(OverflowError, project_profit, 1e308)
    rejects(ValueError, bisection, lambda x: math.nan if x == 0 else x, -1, 1)
    assert bisection(lambda x: x, -1e308, 1e308)[0] == 0
    right = math.nextafter(1, 2)

    def adjacent(x: float) -> float:
        return (x-1) - math.ulp(1)/2

    assert bisection(adjacent, 1, right)[2] == 0
    rejects(ArithmeticError, bisection, adjacent, 1, right, tolerance=math.ulp(1)/2)
    # A jump can narrow the interval without ever giving a zero residual.
    def jump(x: float) -> float:
        return -1 if x < 0 else 1

    estimate, _, _ = bisection(jump, -1, 1)
    assert abs(jump(estimate)) == 1

    for k in range(-50, 51):
        target = Fraction(k, 53)
        for direction in (-1, 1):
            def linear(x: float) -> float:
                return float(direction*(Fraction(x)-target))

            for tol in (1e-3, 1e-8, 1e-13):
                estimate, (lo, hi), _ = bisection(linear, -1, 1, tolerance=tol)
                assert lo <= target <= hi
                assert abs(Fraction(estimate)-target) <= tol
    for term in (1, 2, 5, 10, 20):
        for k in range(-4, 9):
            rate = Fraction(k, 16)
            flows = tuple(range(1, term+1))
            expected = sum(Fraction(c)/(1+rate)**i for i, c in enumerate(flows, 1)) - 100
            assert bond_yield_residual(float(rate), flows, 100) == float(expected)
    for k in range(-8, 17):
        def single(y: float) -> float:
            return bond_yield_residual(y, (32+k,), 32)

        estimate, (lo, hi), _ = bisection(single, -0.5, 0.75)
        assert lo <= k/32 <= hi and abs(estimate-k/32) <= 1e-10
    print("PASS: 606 bracket checks, 65 direct bond values and 25 known yields")
    print("PASS: Section 7.7 reference checks")

if __name__ == "__main__":
    run()
