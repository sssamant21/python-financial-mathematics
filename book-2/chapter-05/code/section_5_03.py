"""Section 5.3: first-order balance recurrences and reconciliation."""
import math
from collections.abc import Iterable, Sequence

Row = dict[str, float]
Result = tuple[list[float], list[Row]]


def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} is outside finite float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def balance_ledger(initial: float, rates: Iterable[float], cash_flows: Iterable[float],
                   timing: str = "end",
                   allow_negative: bool = True) -> Result:
    """Return (balances, ledger) for one rate and cash flow per period."""
    opening = finite(initial, "initial")
    if timing not in ("end", "begin"):
        raise ValueError("timing must be 'end' or 'begin'")
    if type(allow_negative) is not bool:
        raise TypeError("allow_negative must be bool")
    if not allow_negative and opening < 0:
        raise ValueError("initial balance cannot be negative")
    rate_values = tuple(finite(x, "rate") for x in rates)
    flows = tuple(finite(x, "cash_flow") for x in cash_flows)
    if len(rate_values) != len(flows):
        raise ValueError("rates and cash_flows must have equal length")
    if any(rate <= -1 for rate in rate_values):
        raise ValueError("each period growth factor must be positive")
    balances = [opening]
    ledger: list[Row] = []
    for period, (rate, cash_flow) in enumerate(zip(rate_values, flows), 1):
        previous = balances[-1]
        interest_base = previous if timing == "end" else previous + cash_flow
        if not allow_negative and interest_base < 0:
            raise ValueError(f"period {period} would overdraw at the start")
        interest = interest_base * rate
        closing = interest_base * (1 + rate)
        if timing == "end":
            closing += cash_flow
        if not math.isfinite(closing) or not math.isfinite(interest):
            raise OverflowError("nonfinite balance or interest")
        if not allow_negative and closing < 0:
            raise ValueError(f"period {period} would produce negative balance")
        rounding_adjustment = math.fsum((closing,-previous,-interest,-cash_flow))
        ledger.append({
            "period": period,
            "opening_balance": previous,
            "periodic_rate": rate,
            "cash_flow": cash_flow,
            "interest": interest,
            "closing_balance": closing,
            "rounding_adjustment": rounding_adjustment,
        })
        balances.append(closing)
    return balances, ledger

def constant_rate_path(initial: float, periodic_rate: float, cash_flows: Iterable[float],
                       timing: str = "end", allow_negative: bool = True) -> Result:
    flows = tuple(cash_flows)
    rate = finite(periodic_rate, "periodic_rate")
    if rate <= -1:
        raise ValueError("the growth factor must be positive")
    return balance_ledger(initial, [rate] * len(flows), flows,
                          timing=timing, allow_negative=allow_negative)

def reconcile(initial: float, balances: Sequence[float],
              ledger: Sequence[Row]) -> tuple[float, float]:
    """Check path continuity and return observed and component changes."""
    start = finite(initial, "initial")
    if len(balances) != len(ledger) + 1 or balances[0] != start:
        raise ValueError("inconsistent balance path")
    for n, row in enumerate(ledger, 1):
        if (row["period"] != n or row["opening_balance"] != balances[n - 1]
                or row["closing_balance"] != finite(balances[n], "balance")):
            raise ValueError(f"ledger and path disagree at period {n}")
    change = balances[-1] - start
    if not math.isfinite(change):
        raise OverflowError("nonfinite balance change")
    components = math.fsum(
        finite(row[key], key) for row in ledger
        for key in ("interest", "cash_flow", "rounding_adjustment")
    )
    return change, components

if __name__ == "__main__":
    path, rows = constant_rate_path(1000, 0.02, (100, 100, 100))
    print("Balances:", path)
    print("Reconciliation:", reconcile(1000, path, rows))
