"""Reference checks for Section 6.1."""
import math
from collections.abc import Callable
from decimal import Decimal
from itertools import product
from typing import Any
from section_6_01 import (
    finite, net_cash_flow, accumulation_factor, future_value, iterative_value)

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(actual: float, expected: float) -> None:
    assert math.isclose(actual, expected, rel_tol=1e-11, abs_tol=1e-10), (
        actual, expected)

def rejects(error: type[Exception], function: Callable[..., object], *args: Any) -> None:
    try:
        function(*args)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def verify_notation() -> None:
    assert sum(k*k for k in range(2, 5)) == 29
    assert math.prod(range(2, 5)) == 24
    assert sum(2*k-1 for k in range(1, 5)) == 16
    assert math.prod(range(1, 5)) == 24
    for n in range(9):
        terms = [k - 2 for k in range(1, n + 1)]
        assert sum(terms) == sum((j + 1) - 2 for j in range(n))
        for m in range(n + 1):
            assert sum(terms) == sum(terms[:m]) + sum(terms[m:])
            assert math.prod(terms) == math.prod(terms[:m]) * math.prod(terms[m:])


def verify_schedules() -> None:
    # Finite decimal products for this grid fit within 28 significant digits.
    for rates in product((-0.25, 0., 0.125), repeat=3):
        q1, q2, q3 = (1 + Decimal(r) for r in rates)
        for flows in product((-125, 0, 50), repeat=3):
            a, b, c = flows
            expected = 100*q1*q2*q3 + a*q2*q3 + b*q3 + c
            assert future_value(100, rates, flows) == float(expected)
            assert iterative_value(100, rates, flows) == float(expected)


def run() -> None:
    verify_notation()
    verify_schedules()
    assert net_cash_flow([2**53+1, -2**53]) == 1
    assert net_cash_flow([1e308, 1e308, -1e308]) == 1e308
    for fn in (future_value, iterative_value):
        assert fn(1e16, [1e-16], [-1e16]) == 1
        assert fn(1e-300, [1]*1100, [0]*1100) == math.ldexp(1e-300, 1100)
        assert fn(1e300, [-0.5]*1100, [0]*1100) == math.ldexp(1e300, -1100)
        rejects(ValueError, fn, 0, (), (1,))
        rejects(OverflowError, fn, 1e308, [1], [0])
    rejects(OverflowError, accumulation_factor, [-0.5]*1100)
    rejects(OverflowError, accumulation_factor, [1]*1100)
    close(net_cash_flow(()), 0)
    close(accumulation_factor(()), 1)
    close(net_cash_flow((100, -40, 60)), 120)
    close(accumulation_factor((0.02, -0.01, 0.03)), 1.040094)
    close(future_value(1000, (), ()), 1000)
    close(future_value(1000, (0.02, -0.01, 0.03), (0, 0, 0)),
          1040.094)
    close(future_value(1000, (0.02, -0.01), (100, -50)), 1058.8)
    close(iterative_value(1000, (0.02, -0.01), (100, -50)), 1058.8)
    for n in range(8):
        rates = tuple(0.01 * ((k % 3) - 1) for k in range(n))
        flows = tuple((k % 2) * 25 - 10 for k in range(n))
        close(future_value(500, rates, flows),
              iterative_value(500, rates, flows))
    rejects(ValueError, future_value, 100, (0.01,), ())
    rejects(ValueError, accumulation_factor, (-1,))
    rejects(ValueError, future_value, 100, (-1,), (0,))
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("inf"), "x")
    print("PASS: Section 6.1 reference checks")

if __name__ == "__main__":
    run()
