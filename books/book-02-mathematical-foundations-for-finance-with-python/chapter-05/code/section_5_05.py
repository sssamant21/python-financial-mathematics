"""Section 5.5: fixed points and equilibria of affine balance recurrences."""
import math
from fractions import Fraction
from typing import TypedDict

from section_5_04 import closed_balance, finite as finite, periods_value as periods_value


class Equilibrium(TypedDict):
    kind: str
    balance: float | None
    stability: str


def _rounded(value: Fraction) -> float:
    result = float(value)
    if not math.isfinite(result) or (result == 0 and value != 0):
        raise OverflowError("result outside usable float range")
    return result


def _fixed_point(i: Fraction, c: Fraction, timing: str) -> Fraction:
    return -(c if timing == "end" else (1 + i) * c) / i


def equilibrium(rate: float, cash_flow: float, timing: str = "end") -> Equilibrium:
    i = finite(rate, "rate")
    c = finite(cash_flow, "cash_flow")
    if i <= -1:
        raise ValueError("periodic accumulation factor must be positive")
    if timing not in ("end", "begin"):
        raise ValueError("timing must be 'end' or 'begin'")
    if i == 0:
        if c == 0:
            return {"kind": "all_balances", "balance": None,
                    "stability": "neutral"}
        return {"kind": "none", "balance": None, "stability": "not_applicable"}
    value = _rounded(_fixed_point(Fraction(i), Fraction(c), timing))
    # A tiny negative rate can round to a growth factor of exactly one.
    return {"kind": "unique", "balance": value,
            "stability": "attracting" if i < 0 else "repelling"}


def deviation_balance(initial: float, rate: float, cash_flow: float,
                      periods: int, timing: str = "end") -> float:
    b0 = Fraction(finite(initial, "initial"))
    i = Fraction(finite(rate, "rate"))
    c = Fraction(finite(cash_flow, "cash_flow"))
    n = periods_value(periods)
    if i <= -1 or timing not in ("end", "begin"):
        raise ValueError("require rate > -1 and timing 'end' or 'begin'")
    if n == 0 or i == 0:
        return _rounded(b0 + n * c)
    star = _fixed_point(i, c, timing)
    if b0 == star:
        return float(b0)
    q = 1 + i
    if n * max(q.numerator.bit_length(), q.denominator.bit_length()) > 100_000:
        # Section 5.4 keeps the power bounded in memory for long horizons.
        return closed_balance(initial, rate, cash_flow, n, timing)
    return _rounded(star + q**n * (b0 - star))


def iterative_balance(initial: float, rate: float, cash_flow: float,
                      periods: int, timing: str = "end") -> float:
    b = finite(initial, "initial")
    i = finite(rate, "rate")
    c = finite(cash_flow, "cash_flow")
    n = periods_value(periods)
    if i <= -1:
        raise ValueError("periodic accumulation factor must be positive")
    if timing not in ("end", "begin"):
        raise ValueError("timing must be 'end' or 'begin'")
    for _ in range(n):
        b = (1+i)*b+c if timing == "end" else (b+c)*(1+i)
        if not math.isfinite(b):
            raise OverflowError("balance outside finite float range")
    return b

if __name__ == "__main__":
    for rate, flow in ((0.02, -100), (-0.1, 50), (0, 0), (0, 50)):
        print("rate=", rate, "flow=", flow, equilibrium(rate, flow))
    print("Below unstable equilibrium:",
          deviation_balance(4000, 0.02, -100, 4))
