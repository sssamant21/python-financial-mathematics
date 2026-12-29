"""Reference and boundary checks for the Chapter 6 valuation project."""
import math
from collections.abc import Callable
from fractions import Fraction
from random import Random

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_6_09 import (
    number, inputs, closed_form, direct_sum, verify, perpetuity, tail)

def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-10, abs_tol=1e-9), (a, b)

def rejects(error: type[Exception], function: Callable[..., object], *args: object) -> None:
    try:
        function(*args)
    except error:
        return
    raise AssertionError(f"expected {error.__name__}")

def run() -> None:
    cases = 0
    for first in (-100, 0, 100):
        for growth, rate in ((0, 0), (0, 0.05), (0.02, 0.05),
                             (0.05, 0.02), (0.04, 0.04),
                             (-0.1, -0.02), (0.050000000001, 0.05)):
            for n in (0, 1, 3, 12):
                for timing in ("end", "begin"):
                    result = verify(first, growth, rate, n, timing)
                    close(result["pv"], direct_sum(first, growth, rate, n, "pv", timing))
                    cases += 1
    close(closed_form(250, 0, 0, 8), 2000)
    close(closed_form(100, 0, 0.02, 3, "fv"), 306.04)
    close(closed_form(100, 0, 0.02, 3, "fv", "begin"), 312.1608)
    close(closed_form(100, 0.04, 0.04, 3), 300/1.04)
    close(perpetuity(100, 0, 0.05), 2000)
    close(perpetuity(100, 0.02, 0.05), 100/0.03)
    close(perpetuity(100, -0.1, 0), 100/0.1)
    for n in (0, 1, 3, 10, 50):
        close(closed_form(100, 0.02, 0.05, n) +
              tail(100, 0.02, 0.05, n), perpetuity(100, 0.02, 0.05))
    rejects(ValueError, perpetuity, 100, 0.05, 0.05)
    rejects(ValueError, perpetuity, 100, 0.06, 0.05)
    rejects(ValueError, closed_form, 100, 0, -1, 3)
    rejects(ValueError, closed_form, 100, -1, 0, 3)
    rejects(ValueError, closed_form, 100, 0, 0, -1)
    rejects(TypeError, closed_form, 100, 0, 0, True)
    rejects(TypeError, number, True, "value")
    rejects(ValueError, number, float("nan"), "value")
    rejects(ValueError, closed_form, 100, 0, 0, 3, "invalid")
    rejects(ValueError, closed_form, 100, 0, 0, 3, "pv", "invalid")
    rejects(ValueError, verify, 100, 0, 0, 3, "end", -1)
    rejects(ValueError, verify, 100, 0, 0, 3, "end", 0, math.inf)
    rejects(OverflowError, closed_form, 100, 0, -0.5, 1100)
    rejects(OverflowError, direct_sum, 100, 0, -0.5, 1100)
    assert closed_form(100, 0, -0.5, 1100, "fv") == 200
    assert direct_sum(0, 2, 0, 1000) == tail(0, 2, 0, 1000) == 0
    assert verify(0, 0, 2, 1000) == {"pv": 0, "fv": 0}
    assert verify(2.0**-500, 0, 1, 1100)["fv"] == 2.0**600
    assert cases == 168

    # Independent forward balances and backward discounting on binary fractions.
    rng = Random(609)
    for _ in range(200):
        cash = rng.randint(-500, 500)
        g, r = rng.randint(-8, 8)/32, rng.randint(-8, 8)/32
        count = rng.randrange(25)
        d = 1 + Fraction(r)
        payments = [Fraction(cash) * (1 + Fraction(g))**k for k in range(count)]
        for when in ("begin", "end"):
            pv, fv = Fraction(0), Fraction(0)
            for payment in payments:
                fv = (fv + payment)*d if when == "begin" else fv*d + payment
            for payment in reversed(payments):
                pv = pv/d + payment if when == "begin" else (pv + payment)/d
            values = verify(cash, g, r, count, when)
            scaled = verify(-3*cash, g, r, count, when)
            for key, target in (("pv", pv), ("fv", fv)):
                close(values[key], float(target))
                close(scaled[key], -3*values[key])
    for amount in (-100, 0, 100):
        for growth, rate in ((-0.2, -0.1), (-0.1, 0), (0, 0.05), (0.02, 0.05)):
            for horizon in (0, 1, 3, 10, 50):
                close(closed_form(amount, growth, rate, horizon) +
                      tail(amount, growth, rate, horizon), perpetuity(amount, growth, rate))
    print("PASS: 400 paired balance scenarios, 800 scaling checks, 60 tail identities")
    print(f"PASS: {cases} valuation scenarios plus boundary checks")

if __name__ == "__main__":
    run()
