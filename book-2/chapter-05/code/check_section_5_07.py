"""Reference checks for Section 5.7."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from typing import Any

from section_5_03 import balance_ledger
from section_5_07 import number, schedule, closed_end_balance, reconcile

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-11, abs_tol=1e-10), (a, b)

def rejects(error: type[Exception], function: Callable[..., object],
            *args: Any, **kwargs: Any) -> None:
    try:
        function(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def verify_paths() -> None:
    for rates in product((-0.25, 0., 0.125), repeat=3):
        factors = [1 + Fraction(i) for i in rates]
        for flows in product((-100, 0, 50), repeat=3):
            for timing in ("end", "begin"):
                path, rows = schedule(200, rates, flows, timing)
                previous, _ = balance_ledger(200, rates, flows, timing)
                assert path == previous
                for n in range(1, 4):
                    expected = 200 * math.prod(factors[:n])
                    for k in range(n):
                        start = k + 1 if timing == "end" else k
                        expected += flows[k] * math.prod(factors[start:n])
                    assert path[n] == float(expected)
                if timing == "end":
                    assert path[-1] == closed_end_balance(200, rates, flows)
                close(*reconcile(200, path, rows))


def run() -> None:
    verify_paths()
    rates = (0.02, -0.01, 0.03)
    flows = (100, -50, 0)
    balances, ledger = schedule(1000, rates, flows)
    for actual, expected in zip(balances, (1000, 1120, 1058.8, 1090.564)):
        close(actual, expected)
    close(ledger[0]["interest"], 20)
    close(ledger[1]["interest"], -11.2)
    close(ledger[2]["interest"], 31.764)
    close(*reconcile(1000, balances, ledger))
    close(closed_end_balance(1000, rates, flows), balances[-1])
    begin, begin_ledger = schedule(1000, rates, flows, "begin")
    for actual, expected in zip(begin, (1000, 1122, 1061.28, 1093.1184)):
        close(actual, expected)
    close(*reconcile(1000, begin, begin_ledger))
    close(schedule(1000, (), ())[0][-1], 1000)
    close(closed_end_balance(1000, (), ()), 1000)
    close(schedule(1000, (0, 0), (100, -50))[0][-1], 1050)
    close(schedule(1000, (0, 0), (100, -50), "begin")[0][-1], 1050)
    rejects(ValueError, schedule, 1000, (0.01,), (100, 100))
    rejects(ValueError, schedule, 1000, (-1,), (100,))
    rejects(ValueError, schedule, 1000, (0.01,), (100,), "bad")
    rejects(ValueError, schedule, 100, (0,), (-200,), allow_negative=False)
    rejects(TypeError, schedule, 100, (), (), "end", 1)
    rejects(TypeError, number, True, "value")
    rejects(ValueError, number, float("nan"), "value")
    rejects(ValueError, reconcile, 1000, [1000, 0, *balances[2:]], ledger)
    rejects(ValueError, reconcile, 999, balances, ledger)
    rejects(ValueError, schedule, 1e16, [math.nextafter(-1, 0)], [-1.5], "end", False)
    rejects(ValueError, schedule, 5e-324, [-0.75], [-1e-323], "begin", False)
    rejects(OverflowError, schedule, 1e308, [1.], [0])
    assert closed_end_balance(1e16, [1e-16], [-1e16]) == 1
    assert schedule(1e16, [1e-16], [-1e16])[0][-1] == 1
    assert schedule(100, [0.1, 0], [100, 0])[0][-1] == 210
    assert schedule(100, [0, 0.1], [100, 0])[0][-1] == 220
    close(math.fsum(row["interest"] for row in begin_ledger), 43.1184)
    print("PASS: Section 5.7 reference checks")

if __name__ == "__main__":
    run()
