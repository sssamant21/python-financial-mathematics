"""Chapter 6 project: finite cash-flow valuation and independent verification."""
import math

from fractions import Fraction

from section_6_02 import finite

from section_6_05 import growing_perpetuity, growing_value
from section_6_06 import growing_tail
from section_6_08 import direct_value

number = finite


def inputs(first_payment: float, growth: float, rate: float, periods: int,
           timing: str, kind: str) -> tuple[float, float, float, int]:
    c, g, r = number(first_payment, "first_payment"), number(growth, "growth"), number(rate, "rate")
    if g <= -1 or r <= -1:
        raise ValueError("growth and discount rates must exceed -1")
    if type(periods) is not int:
        raise TypeError("periods must be an integer")
    if periods < 0:
        raise ValueError("periods must be nonnegative")
    if timing not in ("end", "begin") or kind not in ("pv", "fv"):
        raise ValueError("invalid valuation convention")
    return c, g, r, periods


def closed_form(first_payment: float, growth: float, rate: float, periods: int,
                kind: str = "pv", timing: str = "end") -> float:
    return growing_value(first_payment, growth, rate, periods, kind, timing)


def direct_sum(first_payment: float, growth: float, rate: float, periods: int,
               kind: str = "pv", timing: str = "end") -> float:
    return direct_value(first_payment, growth, rate, periods, kind, timing)


def verify(first_payment: float, growth: float, rate: float, periods: int,
           timing: str = "end", rel_tol: float = 1e-10,
           abs_tol: float = 1e-9) -> dict[str, float]:
    _, _, r, _ = inputs(first_payment, growth, rate, periods, timing, "pv")
    rel_tol, abs_tol = number(rel_tol, "relative tolerance"), number(abs_tol, "absolute tolerance")
    if rel_tol < 0 or abs_tol < 0:
        raise ValueError("tolerances must be nonnegative")
    results = {}
    for kind in ("pv", "fv"):
        analytic = closed_form(first_payment, growth, r, periods, kind, timing)
        enumerated = direct_sum(first_payment, growth, r, periods, kind, timing)
        if not math.isclose(analytic, enumerated, rel_tol=rel_tol, abs_tol=abs_tol):
            raise AssertionError(f"{kind} formula and cash flows differ: {analytic}, {enumerated}")
        results[kind] = analytic
    # Compare at time n without converting the accumulation factor to float.
    if first_payment and periods:
        factor: Fraction = (1 + Fraction(r)) ** periods
        expected = Fraction(results["pv"]) * factor
        actual = Fraction(results["fv"])
        tolerance = max(Fraction(abs_tol), Fraction(rel_tol) * max(abs(actual), abs(expected)))
        if abs(actual - expected) > tolerance:
            raise AssertionError("PV/FV reconciliation failed")
    return results


def perpetuity(first_payment: float, growth: float, rate: float) -> float:
    return growing_perpetuity(first_payment, growth, rate)


def tail(first_payment: float, growth: float, rate: float, completed_periods: int) -> float:
    return growing_tail(first_payment, growth, rate, completed_periods)


def sample_report() -> None:
    for timing in ("end", "begin"):
        for growth, rate in ((0, 0), (0, 0.05), (0.02, 0.05), (0.05, 0.05)):
            results = verify(100, growth, rate, 5, timing)
            pv = direct_sum(100, growth, rate, 5, "pv", timing)
            fv = direct_sum(100, growth, rate, 5, "fv", timing)
            print(f"first=100 timing={timing} growth={growth} rate={rate} n=5 PV={results['pv']:.8f} FV={results['fv']:.8f} direct_PV={pv:.8f} direct_FV={fv:.8f} PASS")
    total = perpetuity(100, 0.02, 0.05)
    first_five = closed_form(100, 0.02, 0.05, 5)
    remainder = tail(100, 0.02, 0.05, 5)
    if not math.isclose(first_five + remainder, total, rel_tol=1e-11):
        raise AssertionError("tail reconciliation failed")
    print(f"growing perpetuity: total={total:.8f}, first5={first_five:.8f}, tail={remainder:.8f} PASS")

if __name__ == "__main__":
    sample_report()
