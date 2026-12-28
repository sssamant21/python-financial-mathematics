"""Chapter 6 assessment using the chapter's verified valuation paths."""
import math
from fractions import Fraction

from section_6_07 import minimum_terms_relative
from section_6_09 import closed_form, direct_sum, inputs
from section_6_09 import perpetuity as _perpetuity, tail as _tail


def valid(first: float, growth: float, rate: float, n: int) -> tuple[float, float, float]:
    c, g, r, _ = inputs(first, growth, rate, n, "end", "pv")
    return c, g, r


def _timing(due: bool) -> str:
    if type(due) is not bool:
        raise TypeError("due must be a boolean")
    return "begin" if due else "end"


def analytic_pv(first: float, growth: float, rate: float, n: int, due: bool = False) -> float:
    return closed_form(first, growth, rate, n, "pv", _timing(due))


def enumerated_pv(first: float, growth: float, rate: float, n: int, due: bool = False) -> float:
    return direct_sum(first, growth, rate, n, "pv", _timing(due))


def future_value(first: float, growth: float, rate: float, n: int, due: bool = False) -> float:
    return closed_form(first, growth, rate, n, "fv", _timing(due))


def perpetuity(first: float, growth: float, rate: float) -> float:
    return _perpetuity(first, growth, rate)


def tail(first: float, growth: float, rate: float, n: int) -> float:
    return _tail(first, growth, rate, n)


def relative_horizon(ratio: float, tolerance: float) -> int:
    return minimum_terms_relative(ratio, tolerance)


def report() -> None:
    payments = [1000 * Fraction(103, 100)**k for k in range(10)]
    print("Contributions (display only):", ", ".join(f"{float(x):.2f}" for x in payments))
    scenarios = [
        ("ordinary annuity", 100, 0, 0.05, 3, False),
        ("growing annuity", 100, 0.03, 0.05, 3, False),
        ("equal growth/discount", 100, 0.04, 0.04, 5, False),
        ("zero rate", 80, 0, 0, 12, False),
        ("capstone end", 1000, 0.03, 0.05, 10, False),
        ("capstone begin", 1000, 0.03, 0.05, 10, True),
    ]
    for label, c, g, r, n, due in scenarios:
        pv = analytic_pv(c, g, r, n, due)
        fv = future_value(c, g, r, n, due)
        direct = enumerated_pv(c, g, r, n, due)
        balance = direct_sum(c, g, r, n, "fv", _timing(due))
        if not all(math.isclose(x, y, rel_tol=1e-11, abs_tol=1e-9)
                   for x, y in ((pv, direct), (fv, balance))):
            raise AssertionError(label)
        print(f"{label}: PV={pv:.8f} FV={fv:.8f} direct PV={direct:.8f} direct FV={balance:.8f} PASS")
    total = perpetuity(1000, 0.03, 0.05)
    first10 = analytic_pv(1000, 0.03, 0.05, 10)
    remainder = tail(1000, 0.03, 0.05, 10)
    if not math.isclose(first10 + remainder, total, rel_tol=1e-11):
        raise AssertionError("tail reconciliation failed")
    print(f"capstone perpetuity={total:.8f} first10={first10:.8f} tail={remainder:.8f} PASS")


if __name__ == "__main__":
    report()
