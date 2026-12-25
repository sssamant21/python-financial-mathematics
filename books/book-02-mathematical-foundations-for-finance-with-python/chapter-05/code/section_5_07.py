"""Variable-rate, signed cash-flow recurrence: Section 5.7."""
import math

from collections.abc import Iterable, Sequence
from fractions import Fraction

from section_5_04 import finite, variable_closed_balance

number = finite

Row = dict[str, float]


def schedule(initial: float, rates: Iterable[float], cash_flows: Iterable[float],
             timing: str = "end", allow_negative: bool = True
             ) -> tuple[list[float], list[Row]]:
    """Carry the exact values of binary inputs between periods."""
    b = number(initial, "initial")
    if timing not in ("end", "begin"):
        raise ValueError("invalid timing")
    if type(allow_negative) is not bool:
        raise TypeError("allow_negative must be bool")
    if not allow_negative and b < 0:
        raise ValueError("negative opening balance")
    values = tuple(number(x, "rate") for x in rates)
    flows = tuple(number(x, "cash_flow") for x in cash_flows)
    if len(values) != len(flows):
        raise ValueError("schedule lengths differ")
    if any(x <= -1 for x in values):
        raise ValueError("growth factors must be positive")
    balances = [b]
    ledger: list[Row] = []
    exact = Fraction(b)
    for n, (rate, cash) in enumerate(zip(values, flows), 1):
        opening = balances[-1]
        base = exact if timing == "end" else exact + Fraction(cash)
        earned = base * Fraction(rate)
        exact += Fraction(cash) + earned
        if not allow_negative and (base < 0 or exact < 0):
            raise ValueError(f"negative balance at period {n}")
        closing, interest = float(exact), float(earned)
        if closing == 0 and exact != 0:
            raise OverflowError("balance underflow")
        residual = Fraction(closing) - Fraction(opening) - Fraction(cash) - Fraction(interest)
        ledger.append({"period": n, "opening": opening, "rate": rate,
                       "interest": interest, "cash_flow": cash, "closing": closing,
                       "rounding_adjustment": float(residual)})
        balances.append(closing)
    return balances, ledger


def closed_end_balance(initial: float, rates: Iterable[float],
                       cash_flows: Iterable[float]) -> float:
    """Accumulate later factors backward using Section 5.4."""
    return variable_closed_balance(initial, rates, cash_flows)


def reconcile(initial: float, balances: Sequence[float],
              ledger: Sequence[Row]) -> tuple[float, float]:
    start = number(initial, "initial")
    if len(balances) != len(ledger) + 1 or balances[0] != start:
        raise ValueError("inconsistent schedule")
    for n, row in enumerate(ledger, 1):
        if (row["period"] != n or row["opening"] != balances[n - 1]
                or row["closing"] != number(balances[n], "balance")):
            raise ValueError(f"inconsistent ledger at period {n}")
    change = balances[-1] - start
    if not math.isfinite(change):
        raise OverflowError("balance change outside float range")
    total = math.fsum(number(row[key], key) for row in ledger
                      for key in ("interest", "cash_flow", "rounding_adjustment"))
    return change, total


if __name__ == "__main__":
    r, c = (0.02, -0.01, 0.03), (100, -50, 0)
    balances, ledger = schedule(1000, r, c)
    print(balances, reconcile(1000, balances, ledger))
