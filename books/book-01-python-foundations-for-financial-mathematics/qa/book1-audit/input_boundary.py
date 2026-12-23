"""Illustrative imports for Sections 2.12 and 20.8.

Use an already-open regular binary file. The producer must be known and the
amounts must be in USD. There is no FX conversion or proof of source identity.
All stream limits here are choices for the demonstration. Configure transport
timeouts and access controls separately. Content is canonical ASCII with LF
line endings and single spaces. A final LF is optional.

The scenario header specifies initial amount, contribution, target and years.
Each later line specifies an annual effective return as a decimal fraction.

USD 25000 USD 5000 USD 100000 20
annual-fraction 0.03
annual-fraction 0.05

The cash-flow header specifies the annual effective discount rate. Each
subsequent row includes a period index, currency and signed amount. Row zero
is today. Later rows are equally spaced one year apart.

annual-fraction 0.10
0 USD -100
1 USD 110
"""

import math
import re
from decimal import Decimal
from typing import BinaryIO, NamedTuple

MAX_BYTES = 131072
MAX_ROWS = 1000


class ScenarioInputs(NamedTuple):
    initial_investment: Decimal
    annual_contribution: Decimal
    target_balance: Decimal
    maximum_years: int
    return_scenarios: tuple[Decimal, ...]


def _lines(stream: BinaryIO) -> list[str]:
    raw = stream.read(MAX_BYTES + 1)
    if len(raw) <= MAX_BYTES and stream.read(1):
        raise ValueError("incomplete initial read")
    if len(raw) > MAX_BYTES or b"\r" in raw:
        raise ValueError("file too long or wrong line endings")
    rows = raw.decode("ascii").removesuffix("\n").split("\n", MAX_ROWS + 1)
    if not 2 <= len(rows) <= MAX_ROWS + 1 or any(
        not row or len(row) > 512 for row in rows
    ):
        raise ValueError("invalid row count or length")
    return rows


def _number(token: str) -> Decimal:
    if len(token) > 102 or not re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?", token):
        raise ValueError("canonical decimal text required")
    value = Decimal(token)
    parts = value.as_tuple()
    if (
        len(parts.digits) > 100
        or not isinstance(parts.exponent, int)
        or parts.exponent < -100
    ):
        raise ValueError("decimal outside teaching bounds")
    return value


def _rate(line: str) -> Decimal:
    unit, token = line.split(" ")
    value = _number(token)
    if unit != "annual-fraction" or value <= -1:
        raise ValueError("annual fraction above minus one required")
    return value


def read_scenarios(stream: BinaryIO) -> ScenarioInputs:
    """Reject the whole file on an invalid field before model evaluation."""
    header, *rates = _lines(stream)
    c1, start, c2, deposit, c3, target, years = header.split(" ")
    if not c1 == c2 == c3 == "USD":
        raise ValueError("expected all amounts in USD")
    if not re.fullmatch(r"[1-9][0-9]?|100", years):
        raise ValueError("invalid horizon")
    a, b, c = map(_number, (start, deposit, target))
    if a <= 0 or b < 0 or c <= 0:
        raise ValueError("invalid shared amounts")
    return ScenarioInputs(a, b, c, int(years), tuple(map(_rate, rates)))


def read_schedule(stream: BinaryIO) -> tuple[list[float], float]:
    """Validate sequence before dropping period labels. Conversion rounds to float."""
    header, *rows = _lines(stream)
    rate = _rate(header)
    if float(rate) <= -1:
        raise ValueError("rounded discount rate at domain boundary")
    values = []
    for expected, row in enumerate(rows):
        period, currency, token = row.split(" ")
        if period != str(expected) or currency != "USD":
            raise ValueError("unexpected period or currency")
        exact = _number(token)
        amount = float(exact)
        if not math.isfinite(amount) or (exact and not amount):
            raise ValueError("amount outside float range")
        values.append(amount)
    return values, float(rate)
