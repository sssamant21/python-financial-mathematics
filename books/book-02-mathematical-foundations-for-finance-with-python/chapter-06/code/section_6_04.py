"""Section 6.4: ordinary annuities and annuities due."""
from decimal import Context, Decimal, Overflow, localcontext
from fractions import Fraction
import math

from section_6_02 import finite as finite, periods as periods


def _validate(rate: float, n: int, kind: str, timing: str) -> None:
    periods(n)
    if finite(rate, "rate") <= -1:
        raise ValueError("rate must exceed -1")
    if kind not in ("pv", "fv") or timing not in ("end", "begin"):
        raise ValueError("invalid valuation convention")


def _rounded(value: Decimal | Fraction) -> float:
    result = float(value)
    if not math.isfinite(result) or (result == 0 and value != 0):
        raise OverflowError("result outside usable float range")
    return result


def _calculate(amount: float, rate: float, n: int, kind: str,
               timing: str, inverse: bool = False) -> float:
    _validate(rate, n, kind, timing)
    value = Decimal(finite(amount, "amount"))
    if inverse and n == 0:
        raise ValueError("no unique payment for zero periods")
    if not n or not value:
        return 0.0
    # Scale or divide before rounding the factor to a float.
    with localcontext(Context(prec=450)):
        i = Decimal(rate)
        q = 1 + i
        try:
            if not i:
                factor = Decimal(n)
            elif kind == "pv":
                factor = (1 - q**(-n)) / i
            else:
                factor = (q**n - 1) / i
            if timing == "begin":
                factor *= q
            return _rounded(value / factor if inverse else value * factor)
        except Overflow as exc:
            raise OverflowError("annuity exceeds working range") from exc


def annuity_factor(rate: float, n: int, kind: str = "pv") -> float:
    """Value of unit end payments."""
    return _calculate(1, rate, n, kind, "end")


def annuity_value(payment: float, rate: float, n: int, kind: str = "pv",
                  timing: str = "end") -> float:
    return _calculate(payment, rate, n, kind, timing)


def payment_for_present_value(present_value: float, rate: float, n: int,
                              timing: str = "end") -> float:
    return _calculate(present_value, rate, n, "pv", timing, inverse=True)


def direct_value(payment: float, rate: float, n: int, kind: str = "pv",
                 timing: str = "end") -> float:
    """Sum dated payments using exact fractions for short schedules."""
    _validate(rate, n, kind, timing)
    c = Fraction(finite(payment, "payment"))
    q = 1 + Fraction(rate)
    dates = range(1, n + 1) if timing == "end" else range(n)
    horizon = 0 if kind == "pv" else n
    return _rounded(sum((c * q**(horizon-k) for k in dates), Fraction(0)))


if __name__ == "__main__":
    for timing in ("end", "begin"):
        print(timing, "PV:", annuity_value(100, 0.02, 3, "pv", timing))
        print(timing, "FV:", annuity_value(100, 0.02, 3, "fv", timing))
