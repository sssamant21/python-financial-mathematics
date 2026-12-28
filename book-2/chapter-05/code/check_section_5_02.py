"""Reference checks for Section 5.2."""
import math
from fractions import Fraction
from typing import Callable, ParamSpec
from section_5_01 import balance_path
from section_5_02 import arithmetic_term, arithmetic_sum, geometric_term, geometric_sum, future_value_end_deposits, count, finite

P = ParamSpec("P")


def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-11, abs_tol=0), (a, b)

def rejects(error: type[Exception], function: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        function(*args, **kwargs)
    except error:
        return
    raise AssertionError("Expected " + error.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    # Generate independent reference terms by repeated exact operations.
    for step in (-2., -1., -.75, 0., .5, 1., 1.05, 2.,
                 math.nextafter(1., 0.), math.nextafter(1., 2.)):
        d = Fraction(step)
        a = g = Fraction(3)
        total_a = total_g = Fraction(0)
        for k in range(21):
            close(arithmetic_term(3, step, k), float(a))
            close(geometric_term(3, step, k), float(g))
            close(arithmetic_sum(3, step, k), float(total_a))
            close(geometric_sum(3, step, k), float(total_g))
            total_a += a
            total_g += g
            a += d
            g *= d
    for rate in (-.25, -1e-12, -1e-16, 0., 1e-16, 1e-12, .1):
        amount = Fraction(0)
        path = balance_path(0, rate, [100]*20)
        for k in range(21):
            actual = future_value_end_deposits(100, rate, k)
            close(actual, float(amount))
            close(actual, path[k])
            amount = amount * (1 + Fraction(rate)) + 100
    for tiny in (-1e-16, 1e-16):
        value = future_value_end_deposits(1, tiny, 1_000_000)
        correction = tiny * (1_000_000 * 999_999 // 2)
        assert abs((value - 1_000_000) - correction) < 1e-9
    close(arithmetic_sum(1e308, 0, 1), 1e308)
    close(arithmetic_term(-1e308, 1e308, 2), 1e308)
    close(geometric_term(1e-300, 2, 1100), float(Fraction(1e-300) * 2**1100))
    close(geometric_sum(1e-300, 2, 1100), float(Fraction(1e-300) * (2**1100-1)))
    close(future_value_end_deposits(1e-300, 1e-16, 2), 2e-300)
    close(future_value_end_deposits(0, 1, 1100), 0)
    close(geometric_term(0, 2, 1100), 0)
    close(geometric_sum(0, -2, 1100), 0)
    rejects(OverflowError, arithmetic_sum, 1e308, 0, 2)
    rejects(OverflowError, geometric_term, 1, .5, 1100)
    rejects(OverflowError, geometric_sum, 1, 2, 1100)
    rejects(OverflowError, geometric_sum, 1, 2, 10**9)
    rejects(OverflowError, future_value_end_deposits, 1, 1, 1100)
    rejects(TypeError, geometric_sum, 1, 2, 1.5)
    rejects(ValueError, geometric_term, 1, math.inf, 0)
    rejects(ValueError, future_value_end_deposits, 1, -1.2, 0)
    close(arithmetic_term(7, 3, 4), 19)
    close(arithmetic_sum(5, 2, 10), 140)
    close(arithmetic_sum(100, 10, 4), 460)
    close(arithmetic_sum(10, -2, 0), 0)
    close(arithmetic_sum(10, 0, 5), 50)
    close(geometric_term(100, 1.05, 4), 100 * 1.05**4)
    close(geometric_sum(3, 2, 4), 45)
    close(geometric_sum(3, -2, 4), -15)
    close(geometric_sum(3, 0, 4), 3)
    close(geometric_sum(3, 1, 4), 12)
    close(geometric_sum(3, 2, 0), 0)
    close(future_value_end_deposits(100, 0.1, 3), 331)
    close(future_value_end_deposits(100, 0, 3), 300)
    close(future_value_end_deposits(100, -0.1, 3), 271)
    close(future_value_end_deposits(100, 0.05, 0), 0)
    for n in range(1, 8):
        close(arithmetic_sum(5, 2, n), sum(arithmetic_term(5, 2, k) for k in range(n)))
        close(geometric_sum(2, 1.2, n), sum(geometric_term(2, 1.2, k) for k in range(n)))
    rejects(ValueError, future_value_end_deposits, 100, -1, 2)
    rejects(ValueError, arithmetic_term, 1, 1, -1)
    rejects(TypeError, count, True)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 5.2 reference checks")

if __name__ == "__main__":
    run()
