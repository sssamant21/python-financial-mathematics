"""Rate representation, calendar boundaries, and exact accrual checks."""

from datetime import date, datetime, timedelta
from fractions import Fraction as Q
from itertools import product
import json
from collections.abc import Callable
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from typing import Any
from decimal import Decimal, localcontext
from section_1_10 import (
    AccrualReport,
    main,
    rational,
    decimal_rate,
    year_fraction,
    simple_accrual,
)

if not __debug__:
    raise RuntimeError("run without -O: assertions are required")
counts: dict[str, int] = {}


def count(name: str) -> None:
    counts[name] = counts.get(name, 0) + 1


for r in [Q(-1, 100), Q(0), Q(1, 100), Q(3, 50), Q(5)]:
    for name, scale in [("decimal", 1), ("percent", 100), ("basis_points", 10000)]:
        assert decimal_rate(r * scale, representation=name) == r
        count("rate_cases")
assert decimal_rate(5, representation="decimal") == 5
assert decimal_rate(5, representation="percent") == Q(1, 20)
# Independently known calendar lengths, including century leap-year rules.
intervals = [
    (date(2025, 1, 1), date(2025, 1, 31), 30),
    (date(2024, 2, 28), date(2024, 3, 1), 2),
    (date(2025, 2, 28), date(2025, 3, 1), 1),
    (date(2000, 2, 28), date(2000, 3, 1), 2),
    (date(1900, 2, 28), date(1900, 3, 1), 1),
    (date(2024, 1, 1), date(2025, 1, 1), 366),
    (date(2025, 1, 1), date(2026, 1, 1), 365),
    (date(2025, 12, 31), date(2026, 1, 1), 1),
    (date(2025, 1, 1), date(2025, 1, 1), 0),
]
for start, end, days in intervals:
    for convention, denominator in [("ACT/360", 360), ("ACT/365F", 365)]:
        alpha = year_fraction(start, end, convention=convention)
        assert alpha == Q(days, denominator)
        count("calendar_cases")
        for p, r in product([Q(0), Q(1), Q(10000)], [Q(-1, 100), Q(0), Q(3, 50)]):
            report = simple_accrual(
                principal=p,
                currency="USD",
                rate=r * 100,
                representation="percent",
                start=start,
                end=end,
                convention=convention,
            )
            assert report["interest"] == Q(p * r * days, denominator)
            assert report["currency"] == "USD" and report["decimal_rate"] == r
            assert (
                report["principal"],
                report["start"],
                report["end"],
                report["convention"],
                report["year_fraction"],
            ) == (p, start.isoformat(), end.isoformat(), convention, alpha)
            count("accrual_cases")
# Additivity follows from fixed denominators and constant principal/rate.
for convention in ["ACT/360", "ACT/365F"]:
    a, b, c = date(2024, 2, 28), date(2024, 3, 1), date(2025, 1, 1)
    assert year_fraction(a, c, convention=convention) == year_fraction(
        a, b, convention=convention
    ) + year_fraction(b, c, convention=convention)
    count("additivity_cases")
policy: dict[str, Any] = dict(
    principal=10000,
    currency="USD",
    rate=6,
    representation="percent",
    start=date(2025, 1, 1),
    end=date(2025, 1, 31),
    convention="ACT/360",
)


def with_changes(**changes: object) -> AccrualReport:
    inputs = policy.copy()
    inputs.update(changes)
    return simple_accrual(**inputs)


assert simple_accrual(**policy)["interest"] == 50
assert with_changes(convention="ACT/365F")["interest"] == Q(3600, 73)
bad_date: Any = "2025-01-01"
bad_convention: Any = {}
invalid: list[tuple[Callable[[], object], type[Exception]]] = [
    (lambda: decimal_rate(5, representation=[]), ValueError),
    (lambda: year_fraction(date.min, date.max, convention=bad_convention), ValueError),
    (lambda: with_changes(rate=True), TypeError),
    (lambda: with_changes(end=datetime(2025, 1, 31)), TypeError),
    (lambda: with_changes(convention="ACT/ACT"), ValueError),
    (lambda: with_changes(representation="Percent"), ValueError),
    (lambda: rational(0.05), TypeError),
    (lambda: rational(True), TypeError),
    (lambda: rational(None), TypeError),
    (lambda: rational("NaN"), ValueError),
    (lambda: rational("1/0"), ZeroDivisionError),
    (lambda: decimal_rate(5, representation="pct"), ValueError),
    (
        lambda: year_fraction(date(2025, 1, 1), date(2024, 1, 1), convention="ACT/360"),
        ValueError,
    ),
    (
        lambda: year_fraction(bad_date, date(2025, 1, 1), convention="ACT/360"),
        TypeError,
    ),
    (
        lambda: year_fraction(
            datetime(2025, 1, 1), date(2025, 1, 2), convention="ACT/360"
        ),
        TypeError,
    ),
    (
        lambda: year_fraction(date(2025, 1, 1), date(2025, 1, 2), convention="ACT/365"),
        ValueError,
    ),
    (lambda: with_changes(principal=-1), ValueError),
]


def invalid_currency(currency: object) -> Callable[[], object]:
    return lambda: with_changes(currency=currency)


for currency in ["usd", "US", "USDD", "12A", None, "ÉUR"]:
    invalid.append((invalid_currency(currency), ValueError))
for operation, error in invalid:
    try:
        operation()
    except error:
        pass
    else:
        raise AssertionError(f"expected {error.__name__}")
    count("rejected_calls")
# Exercise values and scale checks use exact inputs.
assert 75 * 18 == 1350
assert Q("1.2") * 10**6 + 350 * 10**3 == 1550000 == Q("1.55") * 10**6
assert 100 * Q("1.10") == 110 and 110 / Q("1.10") == 100
assert Q("0.035") - Q("0.03") == decimal_rate(50, representation="basis_points")
assert (Q("0.035") - Q("0.03")) / Q("0.03") == Q(1, 6)
with localcontext() as context:
    context.prec = 50
    monthly = Decimal("1.12") ** (Decimal(1) / 12) - 1
    assert abs((1 + monthly) ** 12 - Decimal("1.12")) < Decimal("1e-46")
    assert round(monthly * 100, 6) == Decimal("0.948879")
    assert round(Decimal("1.01") ** 12, 6) == Decimal("1.126825")
for basis, expected in (("ACT/360", Q(150)), ("ACT/365F", Q(10800, 73))):
    for label, quote in (("decimal", "0.05"), ("percent", 5), ("basis_points", 500)):
        worked = simple_accrual(
            principal=12000,
            currency="USD",
            rate=quote,
            representation=label,
            start=date(2025, 1, 1),
            end=date(2025, 4, 1),
            convention=basis,
        )
        assert worked["interest"] == expected
        count("exercise_accruals")
    for split in (0, 1, 59, 60, 365, 366):
        start = date(2024, 1, 1)
        middle = start + timedelta(days=split)
        end = date(2025, 1, 1)

        def interest(left: date, right: date) -> Q:
            return simple_accrual(
                principal=10000,
                currency="USD",
                rate=-2,
                representation="percent",
                start=left,
                end=right,
                convention=basis,
            )["interest"]

        assert interest(start, middle) + interest(middle, end) == interest(start, end)
        count("split_accruals")
module = Path(__file__).with_name("section_1_10.py")
lesson = next(module.parent.parent.glob("1.10-*.md")).read_text(encoding="utf-8")
assert lesson.split("```python\n", 1)[1].split("```", 1)[0] == module.read_text(
    encoding="utf-8"
)
capture = StringIO()
with redirect_stdout(capture):
    main()
assert (
    capture.getvalue()
    == lesson.split("Expected output:", 1)[1]
    .split("```text\n", 1)[1]
    .split("```", 1)[0]
)
print("PASS: " + json.dumps(counts, sort_keys=True))
