"""Reference checks for Section 5.8."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from typing import Any
from section_5_07 import schedule
from section_5_08 import number, simulate_withdrawals, zero_rate_first_infeasible

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-11, abs_tol=1e-10), (a, b)

def rejects(error: type[Exception], function: Callable[..., object], *args: Any, **kwargs: Any) -> None:
    try:
        function(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def check_grid() -> None:
    for rates in product((-0.25, 0., 0.125), repeat=3):
        for amounts in product((0, 50, 125), repeat=3):
            for timing in ("begin", "end"):
                path, _ = schedule(100, rates, (-w for w in amounts), timing)
                fail = next((n for n in range(1, 4) if path[n] < 0), None)
                for policy in ("reject", "partial"):
                    result = simulate_withdrawals(100, rates, amounts, timing, policy)
                    assert result["first_infeasible"] == fail
                    assert len(result["ledger"]) == (fail or 3)
                    for n, row in enumerate(result["ledger"], 1):
                        funds = path[n-1] * (1 + rates[n-1] if timing == "end" else 1)
                        assert row["available"] == funds
                        assert row["feasible"] == (n != fail)
                        if n == fail:
                            paid = funds if policy == "partial" else 0.
                            assert row["paid"] == paid and row["closing"] == funds - paid
                        else:
                            assert row["paid"] == amounts[n-1] and row["closing"] == path[n]
                    assert result["closing_balance"] == result["ledger"][-1]["closing"]


def run() -> None:
    check_grid()
    for start in range(41):
        for amount in range(1, 11):
            n = zero_rate_first_infeasible(start, amount)
            assert (n-1)*amount <= start < n*amount
    assert zero_rate_first_infeasible(1, 0.1) == 10
    assert simulate_withdrawals(1, [0]*10, [0.1]*10)["first_infeasible"] == 10
    assert zero_rate_first_infeasible(2**53 + 1, 1) == 2**53 + 2
    assert zero_rate_first_infeasible(1e308, 5e-324) == int(1e308)*2**1074 + 1
    assert simulate_withdrawals(1, [-1e-20], [1])["first_infeasible"] == 1
    assert simulate_withdrawals(100, [0.1], [105], "begin")["closing_balance"] == 100
    assert simulate_withdrawals(500, [0.01]*3, [200]*3, policy="partial")["closing_balance"] == 0
    for i in (-0.25, 0.125):
        for n in range(1, 9):
            q = 1 + Fraction(i)
            amount_due = q**n
            principal = sum(q**j for j in range(n))
            result = simulate_withdrawals(float(principal), [i]*(n+1), [float(amount_due)]*(n+1))
            assert result["first_infeasible"] == n+1
            assert result["ledger"][n-1]["closing"] == 0
    zero = simulate_withdrawals(500, (0,)*3, (200,)*3)
    assert zero["first_infeasible"] == 3
    close(zero["ledger"][0]["closing"], 300)
    close(zero["ledger"][1]["closing"], 100)
    close(zero["ledger"][2]["paid"], 0)
    close(zero["closing_balance"], 100)
    partial = simulate_withdrawals(500, (0,)*3, (200,)*3, policy="partial")
    assert partial["first_infeasible"] == 3
    close(partial["ledger"][2]["paid"], 100)
    close(partial["closing_balance"], 0)
    interest = simulate_withdrawals(500, (0.01,)*3, (200,)*3)
    assert interest["first_infeasible"] == 3
    close(interest["ledger"][2]["available"], 109.1305)
    exact = simulate_withdrawals(1000, (0,)*5, (250,)*5)
    assert exact["first_infeasible"] == 5
    close(exact["ledger"][3]["closing"], 0)
    assert exact["ledger"][3]["feasible"]
    begin = simulate_withdrawals(100, (0.1,), (105,), timing="begin")
    assert begin["first_infeasible"] == 1
    end = simulate_withdrawals(100, (0.1,), (105,), timing="end")
    assert end["first_infeasible"] is None
    close(end["closing_balance"], 5)
    assert zero_rate_first_infeasible(500, 200) == 3
    assert zero_rate_first_infeasible(1000, 250) == 5
    assert simulate_withdrawals(0, (), ())["first_infeasible"] is None
    rejects(ValueError, simulate_withdrawals, -1, (), ())
    rejects(ValueError, simulate_withdrawals, 100, (0,), (1, 2))
    rejects(ValueError, simulate_withdrawals, 100, (-1,), (1,))
    rejects(ValueError, simulate_withdrawals, 100, (0,), (-1,))
    rejects(ValueError, simulate_withdrawals, 100, (0,), (1,), "bad")
    rejects(ValueError, zero_rate_first_infeasible, 100, 0)
    rejects(TypeError, number, True, "x")
    rejects(ValueError, number, float("nan"), "x")
    print("PASS: Section 5.8 reference checks")

if __name__ == "__main__":
    run()
