"""Reference checks for Section 5.9."""
import math
from collections.abc import Callable
from dataclasses import replace
from itertools import product
from typing import Any

from section_5_07 import schedule
from section_5_08 import simulate_withdrawals
from section_5_09 import (
    Period, finite, run_engine, reconcile, closed_form_reference)

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-11, abs_tol=1e-10), (a, b)

def rejects(error: type[Exception], fn: Callable[..., object], *args: Any, **kwargs: Any) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def check_grid() -> None:
    for rates in product((-0.25, 0., 0.125), repeat=3):
        for flows in product((-125, 0, 50), repeat=3):
            periods = tuple(Period(r, c) for r, c in zip(rates, flows))
            for timing in ("begin", "end"):
                path, _ = schedule(100, rates, flows, timing)
                full = run_engine(100, periods, timing)
                assert [row["closing"] for row in full.ledger] == path[1:]
                assert full.closing == closed_form_reference(100, periods, timing)
                close(*reconcile(full))
                limited = run_engine(100, periods, timing, False)
                fail = next((n for n in range(1, 4) if path[n] < 0), None)
                assert limited.first_rejected == fail
                assert len(limited.ledger) == (fail or 3)
                executed = list(periods[:fail-1] if fail else periods)
                if fail and timing == "end":
                    executed.append(Period(rates[fail-1], 0))
                assert limited.closing == closed_form_reference(100, executed, timing)
                close(*reconcile(limited))
                if max(flows) <= 0:
                    prior = simulate_withdrawals(100, rates, [-x for x in flows], timing)
                    assert prior["first_infeasible"] == fail
                    assert prior["closing_balance"] == limited.closing


def run() -> None:
    check_grid()
    assert run_engine(1, [Period(-1e-20, -1)], "end", False).first_rejected == 1
    assert run_engine(2**53, [Period(0, -(2**53+1))], "begin", False).first_rejected == 1
    assert closed_form_reference(1e16, [Period(1e-16, -1e16)]) == 1
    assert run_engine(1e16, [Period(1e-16, -1e16)]).closing == 1
    assert closed_form_reference(1e-300, [Period(1, 0)]*1100) == math.ldexp(1e-300, 1100)
    scenario = (Period(0.02, 100), Period(-0.01, -50), Period(0.03, 0))
    result = run_engine(1000, scenario, allow_negative=False)
    close(result.closing, 1090.564)
    close(run_engine(1000, scenario[:2]+(Period(0.03, 50),)).closing, 1140.564)
    rejects(ValueError, reconcile, replace(result, closing=0))
    rejects(ValueError, reconcile, replace(result, first_rejected=1))
    rejects(ValueError, reconcile, replace(result, ledger=result.ledger[::-1]))
    assert result.first_rejected is None
    close(*reconcile(result))
    close(closed_form_reference(1000, scenario), result.closing)
    begin = run_engine(1000, scenario, "begin")
    close(begin.closing, 1093.1184)
    close(closed_form_reference(1000, scenario, "begin"), begin.closing)
    close(*reconcile(begin))
    withdrawals = (Period(0.01, -200),)*3
    rejected = run_engine(500, withdrawals, allow_negative=False)
    assert rejected.first_rejected == 3
    assert len(rejected.ledger) == 3
    close(rejected.closing, 109.1305)
    assert rejected.ledger[-1]["applied"] == 0
    assert not rejected.ledger[-1]["accepted"]
    close(*reconcile(rejected))
    end = run_engine(100, (Period(0.1, -105),), allow_negative=False)
    start = run_engine(100, (Period(0.1, -105),), "begin", False)
    close(end.closing, 5)
    assert end.first_rejected is None
    assert start.first_rejected == 1
    close(start.closing, 100)
    close(*reconcile(start))
    exact = run_engine(1000, (Period(0, -250),)*4, allow_negative=False)
    close(exact.closing, 0)
    assert exact.first_rejected is None
    empty = run_engine(100, ())
    close(empty.closing, 100)
    close(closed_form_reference(100, ()), 100)
    for timing in ("end", "begin"):
        for n in range(6):
            periods = tuple(Period(0.02, 20) for _ in range(n))
            calculated = run_engine(100, periods, timing)
            close(calculated.closing, closed_form_reference(100, periods, timing))
            close(*reconcile(calculated))
    rejects(ValueError, run_engine, -1, (), "end", False)
    rejects(ValueError, run_engine, 100, (Period(-1, 0),))
    rejects(ValueError, run_engine, 100, (), "bad")
    rejects(TypeError, run_engine, 100, (), "end", 1)
    rejects(TypeError, run_engine, 100, (object(),))
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 5.9 reference checks")

if __name__ == "__main__":
    run()
