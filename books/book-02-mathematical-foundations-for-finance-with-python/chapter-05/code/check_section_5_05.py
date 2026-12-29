"""Reference checks for Section 5.5."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from typing import Any

from section_5_03 import constant_rate_path
from section_5_04 import closed_balance
from section_5_05 import (
    finite, periods_value, equilibrium, deviation_balance, iterative_balance)

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float | None, b: float, rel: float = 1e-11, absolute: float = 1e-9) -> None:
    assert a is not None
    assert math.isclose(a, b, rel_tol=rel, abs_tol=absolute), (a, b)

def rejects(error: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def check_paths() -> None:
    for rate, flow, timing in product((-0.5, -0.125, 0., 0.125, 0.5),
                                      (-100, 0, 50), ("end", "begin")):
        state = equilibrium(rate, flow, timing)
        if rate:
            star = state["balance"]
            assert star is not None
            assert state["stability"] == ("attracting" if rate < 0 else "repelling")
            assert iterative_balance(star, rate, flow, 1, timing) == star
        else:
            assert state["kind"] == ("none" if flow else "all_balances")
            assert state["stability"] == ("not_applicable" if flow else "neutral")
        for initial in (-50, 0, 500):
            path, _ = constant_rate_path(initial, rate, [flow] * 12, timing)
            expected = Fraction(initial)
            for n in range(13):
                actual = deviation_balance(initial, rate, flow, n, timing)
                assert actual == float(expected)
                close(actual, path[n])
                assert actual == closed_balance(initial, rate, flow, n, timing)
                base = expected + (flow if timing == "begin" else 0)
                expected += base * Fraction(rate) + flow


def check_boundaries() -> None:
    assert equilibrium(-1e-20, 1)["stability"] == "attracting"
    assert equilibrium(1e-20, 1)["stability"] == "repelling"
    assert equilibrium(2, -1e308, "begin")["balance"] == 1.5e308
    assert deviation_balance(3, 1e-20, 1, 0) == 3
    assert deviation_balance(3, 1e-20, 1, 1) == 4
    assert deviation_balance(1, 5e-324, 1, 1) == 2
    assert deviation_balance(1, 1, -1, 1100) == 1
    assert deviation_balance(2, 1, -1, 1100, "begin") == 2
    assert deviation_balance(1, -0.5, 1, 100_000) == 2
    assert deviation_balance(4000, 0.02, -100, 81) > 0
    assert deviation_balance(4000, 0.02, -100, 82) < 0
    rejects(OverflowError, equilibrium, 5e-324, 1)
    rejects(OverflowError, equilibrium, 4, 5e-324)
    rejects(OverflowError, deviation_balance, 0, 0, 1e308, 2)
    rejects(ValueError, deviation_balance, 0, -1, 1, 0)
    rejects(ValueError, deviation_balance, 0, 0, 1, 0, "invalid")


def run() -> None:
    check_paths()
    check_boundaries()
    stable = equilibrium(-0.1, 50)
    assert stable["kind"] == "unique" and stable["stability"] == "attracting"
    close(stable["balance"], 500)
    unstable = equilibrium(0.02, -100)
    assert unstable["kind"] == "unique" and unstable["stability"] == "repelling"
    close(unstable["balance"], 5000)
    close(deviation_balance(5000, 0.02, -100, 20), 5000)
    close(deviation_balance(4000, 0.02, -100, 4), 3917.56784)
    close(deviation_balance(100, -0.1, 50, 4), 500-400*0.9**4)
    close(equilibrium(0.02, -100, "begin")["balance"], 5100)
    assert equilibrium(0, 0)["kind"] == "all_balances"
    assert equilibrium(0, 50)["kind"] == "none"
    close(deviation_balance(1000, 0, 0, 20), 1000)
    close(deviation_balance(1000, 0, 50, 20), 2000)
    for rate in (-0.3, -0.05, 0, 0.01, 0.2):
        for timing in ("end", "begin"):
            for n in (0, 1, 2, 5, 15):
                close(deviation_balance(800, rate, 30, n, timing),
                      iterative_balance(800, rate, 30, n, timing))
    rejects(ValueError, equilibrium, -1, 50)
    rejects(ValueError, equilibrium, 0.1, 50, "invalid")
    rejects(ValueError, deviation_balance, 1000, 0.1, 50, -1)
    rejects(TypeError, periods_value, True)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 5.5 reference checks")

if __name__ == "__main__":
    run()
