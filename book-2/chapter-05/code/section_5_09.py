"""Section 5.9: contribution and withdrawal recurrence engine."""
from dataclasses import dataclass
import math
from collections.abc import Iterable, Mapping
from fractions import Fraction
from types import MappingProxyType

Row = Mapping[str, float]


@dataclass(frozen=True)
class Period:
    rate: float
    cash_flow: float

@dataclass(frozen=True)
class EngineResult:
    initial: float
    closing: float
    ledger: tuple[Row, ...]
    first_rejected: int | None
    timing: str = "end"

def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside finite range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return value  # Preserve exact integers after checking display range.

def normalize(periods: Iterable[Period]) -> tuple[Period, ...]:
    result = []
    for p in periods:
        if not isinstance(p, Period):
            raise TypeError("each period must be a Period")
        rate = finite(p.rate, "rate")
        flow = finite(p.cash_flow, "cash_flow")
        if rate <= -1:
            raise ValueError("growth factor must be positive")
        result.append(Period(rate, flow))
    return tuple(result)

def display(value: Fraction) -> float:
    rounded = float(value)
    if rounded == 0 and value:
        raise OverflowError("nonzero value below display range")
    return rounded


def run_engine(initial: float, periods: Iterable[Period], timing: str = "end",
               allow_negative: bool = True) -> EngineResult:
    opening = finite(initial, "initial")
    if timing not in ("end", "begin"):
        raise ValueError("timing must be end or begin")
    if type(allow_negative) is not bool:
        raise TypeError("allow_negative must be bool")
    if not allow_negative and opening < 0:
        raise ValueError("negative initial balance")
    balance = Fraction(opening)
    ledger: list[Row] = []
    rejected = None
    for index, period in enumerate(normalize(periods), 1):
        start = balance
        rate = Fraction(period.rate)
        requested = Fraction(period.cash_flow)
        available = start * (1 + rate) if timing == "end" else start
        accepted = allow_negative or available + requested >= 0
        applied = requested if accepted else Fraction(0)
        if timing == "end":
            interest = start * rate
        else:
            interest = (start + applied) * rate if accepted else Fraction(0)
        balance = start + interest + applied
        before, after, earned = display(start), display(balance), display(interest)
        residual = Fraction(after) - Fraction(before) - Fraction(earned) - applied
        row: dict[str, float] = {
            "period": index, "opening": before, "rate": period.rate,
            "requested": period.cash_flow, "applied": period.cash_flow if accepted else 0,
            "interest": earned, "closing": after, "accepted": accepted,
            "rounding_adjustment": float(residual),
        }
        ledger.append(MappingProxyType(row))
        if not accepted:
            rejected = index
            break
    return EngineResult(display(Fraction(opening)), display(balance), tuple(ledger),
                        rejected, timing)


def reconcile(result: EngineResult) -> tuple[float, float]:
    """Check ledger continuity and return observed and component changes."""
    previous = result.initial
    total = Fraction(0)
    for n, row in enumerate(result.ledger, 1):
        if row["period"] != n or row["opening"] != previous:
            raise ValueError("broken ledger sequence")
        failed = n == result.first_rejected
        if failed and n != len(result.ledger):
            raise ValueError("rows after rejection")
        if row["accepted"] != (not failed) or row["applied"] != (0 if failed else row["requested"]):
            raise ValueError("inconsistent payment status")
        if failed and result.timing == "begin" and row["interest"] != 0:
            raise ValueError("growth after opening rejection")
        for key in ("interest", "applied", "rounding_adjustment"):
            total += Fraction(row[key])
        previous = row["closing"]
    if previous != result.closing or (result.first_rejected is not None
            and not 1 <= result.first_rejected <= len(result.ledger)):
        raise ValueError("inconsistent result")
    return float(Fraction(result.closing) - Fraction(result.initial)), float(total)


def closed_form_reference(initial: float, periods: Iterable[Period],
                          timing: str = "end") -> float:
    """Accumulate payment weights backward for unrestricted schedules."""
    start = Fraction(finite(initial, "initial"))
    if timing not in ("end", "begin"):
        raise ValueError("timing must be end or begin")
    weight, total = Fraction(1), Fraction(0)
    for period in reversed(normalize(periods)):
        factor = 1 + Fraction(period.rate)
        if timing == "begin":
            weight *= factor
        total += Fraction(period.cash_flow) * weight
        if timing == "end":
            weight *= factor
    return display(start * weight + total)


if __name__ == "__main__":
    scenario = (Period(0.02, 100), Period(-0.01, -50), Period(0.03, 0))
    result = run_engine(1000, scenario, allow_negative=False)
    print("Closing:", result.closing)
    print("Reconciliation:", reconcile(result))
    print("Independent reference:", closed_form_reference(1000, scenario))
