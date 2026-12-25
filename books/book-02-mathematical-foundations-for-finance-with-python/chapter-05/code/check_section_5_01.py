"""Reference checks for Section 5.1."""
import math
from fractions import Fraction
from typing import Callable, ParamSpec
from section_5_01 import (
    finite, count, time_grid, payment_for_period,
    balance_path, present_value_end_payments)

P = ParamSpec("P")


def close(actual: float, expected: float) -> None:
    assert math.isclose(actual, expected, rel_tol=1e-12, abs_tol=0), (
        actual, expected)

def rejects(error: type[Exception], fn: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError(f"expected {error.__name__}")

def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    # Evaluate each date independently using powers, without a recurrence.
    flows = (120, -50, 0, 75, -20)
    for rate in (Fraction(-1, 4), Fraction(0), Fraction(1, 100), Fraction(1, 8)):
        g = 1 + rate
        for timing in ("begin", "end"):
            path = balance_path(1000, float(rate), iter(flows), timing)
            assert len(path) == len(flows) + 1
            for k, actual in enumerate(path):
                expected = 1000*g**k + sum(
                    flow*g**(k-n+int(timing == "begin"))
                    for n, flow in enumerate(flows[:k], 1))
                close(actual, float(expected))
        pv = sum(flow/g**n for n, flow in enumerate(flows, 1))
        close(present_value_end_payments(iter(flows), float(rate)), float(pv))
    for n, value in enumerate(flows, 1):
        close(payment_for_period(flows, n), value)
    for m in (4, 12, 365):
        dates = time_grid(2*m, 1/m)
        assert len(dates) == 2*m + 1
        for k, date in enumerate(dates):
            close(date, float(Fraction(k, m)))
    close(balance_path(1e16, 1e-16, (-1e16,))[-1], 1)
    close(present_value_end_payments((), .05), 0)
    close(present_value_end_payments([0]*1099 + [1e300], 1), float(Fraction(10**300, 2**1100)))
    close(present_value_end_payments([0]*1099 + [1e-300], -.5), float(Fraction(2**1100, 10**300)))
    rejects(OverflowError, time_grid, 2, 1e308)
    rejects(OverflowError, balance_path, 1e308, 1, (0,))
    rejects(OverflowError, present_value_end_payments, (1e308,), -.5)
    rejects(ValueError, balance_path, 100, .1, (1,), "middle")
    rejects(ValueError, payment_for_period, flows, True)
    rejects(ValueError, payment_for_period, (100, math.nan), 1)
    rejects(ValueError, present_value_end_payments, (), -1)
    rejects(TypeError, payment_for_period, {1: 300}, 1)
    rejects(TypeError, balance_path, 100, .1, {10, 20})
    rejects(TypeError, present_value_end_payments, b"ab", .05)
    grid = time_grid(12, 1/12)
    assert len(grid) == 13
    close(grid[0], 0)
    close(grid[9], 0.75)
    close(grid[-1], 1)
    assert len(time_grid(24, 1/12)) == 25
    assert len(time_grid(0, 1/12)) == 1
    close(payment_for_period((100, 200, 300), 1), 100)
    close(payment_for_period((100, 200, 300), 3), 300)
    end = balance_path(1000, 0.01, (100, 100))
    begin = balance_path(1000, 0.01, (100, 100), timing="begin")
    assert len(end) == 3
    close(end[0], 1000)
    close(end[1], 1110)
    close(end[2], 1221.1)
    close(begin[1], 1111)
    close(begin[2], 1223.11)
    close(balance_path(1000, 0, (100, -50))[-1], 1050)
    close(balance_path(1000, 0.01, ())[-1], 1000)
    close(present_value_end_payments((500,), 0.05), 500/1.05)
    close(present_value_end_payments((100, 100), 0), 200)
    rejects(ValueError, time_grid, 12, 0)
    rejects(ValueError, time_grid, -1, 1/12)
    rejects(TypeError, count, True)
    rejects(ValueError, balance_path, 1000, -1, (100,))
    rejects(IndexError, payment_for_period, (100,), 2)
    rejects(ValueError, payment_for_period, (100,), 0)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 5.1 reference checks")

if __name__ == "__main__":
    run()
