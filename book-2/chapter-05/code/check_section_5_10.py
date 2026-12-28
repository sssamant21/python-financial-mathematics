"""Reference checks for Section 5.10 and representative Chapter 05 cases."""
import math
from fractions import Fraction
from section_5_01 import balance_path
from section_5_02 import arithmetic_term, geometric_term
from section_5_03 import constant_rate_path
from section_5_04 import closed_balance
from section_5_05 import equilibrium, deviation_balance
from section_5_06 import periods_to_tolerance, shock_effect
from section_5_07 import schedule
from section_5_08 import simulate_withdrawals
from section_5_10 import assessment_values
from section_5_09 import Period, run_engine, reconcile, closed_form_reference

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(actual: float, expected: float) -> None:
    assert math.isclose(actual, expected, rel_tol=1e-11, abs_tol=1e-10), (
        actual, expected)

def cumulative_checks(values: dict[str, float]) -> None:
    assert [arithmetic_term(100, 25, n) for n in range(5)] == [100, 125, 150, 175, 200]
    close(geometric_term(500, 1.04, 3), values["geometric"])
    path, _ = constant_rate_path(1000, 0.02, [100, 100])
    close(path[1], values["recurrence_first"])
    close(path[2], values["recurrence_second"])
    for rate in (Fraction(-1, 4), Fraction(0), Fraction(1, 50)):
        exact = Fraction(1000)
        for n in range(13):
            close(closed_balance(1000, float(rate), 100, n), float(exact))
            exact = exact * (1 + rate) + 100
    for timing in ("begin", "end"):
        close(balance_path(1000, 0.05, [100], timing)[1], values["timing_" + timing])
    unstable = equilibrium(0.02, -100)
    assert unstable["balance"] == 5000 and unstable["stability"] == "repelling"
    assert equilibrium(-0.1, 50)["stability"] == "attracting"
    for n in (0, 1, 35, 36):
        close(deviation_balance(100, -0.1, 50, n), float(500 - 400 * Fraction(9, 10)**n))
    assert 400 * Fraction(9, 10)**35 > 10 >= 400 * Fraction(9, 10)**36
    assert periods_to_tolerance(0.9, 400, 10) == values["tolerance_period"]
    close(deviation_balance(120, -0.2, 5, 5) - deviation_balance(100, -0.2, 5, 5),
          values["sensitivity"])
    close(shock_effect(1.02, 100, 2, 5), values["shock"])
    for timing, total in (("end", 40.564), ("begin", 43.1184)):
        balances, rows = schedule(1000, [0.02, -0.01, 0.03], [100, -50, 0], timing)
        close(sum(row["interest"] for row in rows), total)
        close(sum(row["cash_flow"] for row in rows), 50)
        close(balances[-1] - 1000, total + 50)
    zero = simulate_withdrawals(500, [0]*3, [200]*3)
    assert zero["first_infeasible"] == 3 and zero["closing_balance"] == 100
    for timing, failed, closing in (("begin", 1, 100), ("end", None, 5)):
        result = simulate_withdrawals(100, [0.1], [105], timing)
        assert result["first_infeasible"] == failed
        close(result["closing_balance"], closing)
    close(closed_form_reference(1000, [Period(0.02, 100), Period(-0.01, -50)]), 1058.8)
    for item, timing, error in [(Period(math.nan, 0), "end", ValueError),
                                (Period(0, True), "end", TypeError),
                                (Period(-1, 0), "end", ValueError),
                                (Period(0, 0), "invalid", ValueError)]:
        try:
            run_engine(100, [item], timing)
        except error:
            continue
        raise AssertionError("invalid input accepted")


def run() -> None:
    values = assessment_values()
    cumulative_checks(values)
    expected = {
        "geometric": 562.432,
        "recurrence_first": 1120,
        "recurrence_second": 1242.4,
        "timing_end": 1150,
        "timing_begin": 1155,
        "stable_equilibrium": 500,
        "tolerance_period": 36,
        "sensitivity": 6.5536,
        "shock": 106.1208,
        "variable_end": 1090.564,
        "variable_begin": 1093.1184,
    }
    assert values.keys() == expected.keys()
    for key, target in expected.items():
        close(values[key], target)
    periods = (Period(0.02, 100), Period(-0.01, -50), Period(0.03, 0))
    for timing in ("end", "begin"):
        result = run_engine(1000, periods, timing, allow_negative=False)
        close(result.closing, values["variable_" + timing])
        close(result.closing, closed_form_reference(1000, periods, timing))
        close(*reconcile(result))
    depletion = run_engine(500, (Period(0.01, -200),) * 3,
                           allow_negative=False)
    assert depletion.first_rejected == 3
    close(depletion.closing, 109.1305)
    close(*reconcile(depletion))
    assert sum(row["requested"] for row in depletion.ledger) == -600
    assert sum(row["applied"] for row in depletion.ledger) == -400
    close(sum(row["interest"] for row in depletion.ledger), 9.1305)
    exact = run_engine(1000, (Period(0, -250),) * 5,
                       allow_negative=False)
    assert exact.first_rejected == 5
    assert exact.ledger[3]["accepted"]
    close(exact.ledger[3]["closing"], 0)
    print("PASS: Section 5.10 cumulative reference checks")

if __name__ == "__main__":
    run()
