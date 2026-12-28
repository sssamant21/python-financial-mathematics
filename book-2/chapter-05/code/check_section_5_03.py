"""Reference checks for Section 5.3."""
import math
from fractions import Fraction
from itertools import product
from collections.abc import Callable
from typing import Any

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")

from section_5_03 import (
    finite, balance_ledger, constant_rate_path, reconcile)

def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-10), (a, b)

def rejects(error: type[Exception], fn: Callable[..., object],
            *args: Any, **kwargs: Any) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def check_paths() -> None:
    # Independently accumulate each flow to the horizon using later factors.
    for rates in product((-2, 0, 3), repeat=3):
        factors = [Fraction(100 + r, 100) for r in rates]
        for flows in product((-200, 0, 100), repeat=3):
            for timing in ("begin", "end"):
                path, rows = balance_ledger(500, (r / 100 for r in rates), flows, timing)
                for n in range(1, 4):
                    expected = 500 * math.prod(factors[:n])
                    for j in range(n):
                        first = j if timing == "begin" else j + 1
                        expected += flows[j] * math.prod(factors[first:n])
                    close(path[n], float(expected))
                close(*reconcile(500, path, rows))


def run() -> None:
    balances, ledger = constant_rate_path(1000, 0.02, (100, 100, 100))
    for a, b in zip(balances, (1000, 1120, 1242.4, 1367.248)):
        close(a, b)
    close(ledger[0]["interest"], 20)
    close(ledger[0]["cash_flow"], 100)
    change, components = reconcile(1000, balances, ledger)
    close(change, components)
    begin, begin_ledger = constant_rate_path(
        1000, 0.02, (100, 100), timing="begin")
    close(begin[1], 1122)
    close(begin[2], 1246.44)
    close(begin_ledger[0]["interest"], 22)
    withdraw, _ = constant_rate_path(500, 0.01, (-200, -200, -200))
    close(withdraw[-1], -90.8695)
    varying, rows = balance_ledger(
        1000, (0.01, -0.02, 0.03), (100, 0, -50))
    for a, b in zip(varying, (1000, 1110, 1087.8, 1070.434)):
        close(a, b)
    close(*reconcile(1000, varying, rows))
    flat, flat_ledger = constant_rate_path(1000, 0, (100, -50))
    close(flat[-1], 1050)
    close(*reconcile(1000, flat, flat_ledger))
    empty, empty_ledger = constant_rate_path(1000, 0.05, ())
    assert empty == [1000] and empty_ledger == []
    close(*reconcile(1000, empty, empty_ledger))
    rejects(ValueError, balance_ledger, 1000, (0.01,), (100, 100))
    rejects(ValueError, balance_ledger, 1000, (-1,), (100,))
    rejects(ValueError, balance_ledger, 1000, (0.01,), (100,), "invalid")
    rejects(ValueError, constant_rate_path, 500, 0.01,
            (-200, -200, -200), allow_negative=False)
    rejects(ValueError, constant_rate_path, -1, 0.01,
            (), allow_negative=False)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    rejects(ValueError, constant_rate_path, 1, -1, ())
    rejects(ValueError, constant_rate_path, 5e-324, -0.75, (-1e-323,), "begin", False)
    rejects(ValueError, reconcile, 999, balances, ledger)
    rejects(ValueError, reconcile, 1000, [1000, 0, *balances[2:]], ledger)
    rejects(ValueError, reconcile, 1000, balances, ledger[::-1])
    rejects(OverflowError, constant_rate_path, 1e308, 1, (0,))
    check_paths()
    print("PASS: Section 5.3 reference checks")

if __name__ == "__main__":
    run()
