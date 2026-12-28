"""Indexing, exact benchmarks, alignment, preservation, and range checks."""

from collections.abc import Callable, Sequence
from contextlib import redirect_stdout
from decimal import FloatOperation, Inexact, localcontext
from io import StringIO
from pathlib import Path
from fractions import Fraction
from itertools import permutations
from math import exp, isclose, inf
import json
from section_1_05 import (
    main,
    Payment,
    portfolio_value,
    dated_payments,
    periodic_payments,
    present_value,
)

if not __debug__:
    raise RuntimeError("run without -O: assertions are required")

names: list[str] = []


def check(name: str, condition: bool) -> None:
    assert condition, name
    names.append(name)


def close(a: float, b: float) -> bool:
    return isclose(a, b, rel_tol=1e-12, abs_tol=1e-10)


def pv(records: Sequence[Payment], rate: float) -> float:
    return present_value(
        periods=[t for t, c in records],
        amounts=[c for t, c in records],
        period_rate=rate,
    )


check(
    "one-based payment times", periodic_payments([100, 120]) == ((1, 100.0), (2, 120.0))
)
check(
    "zero-based payment times",
    periodic_payments([100, 120], first_period=0) == ((0, 100.0), (1, 120.0)),
)
check("empty dated records", dated_payments(periods=[], amounts=[]) == ())
check("empty periodic records", periodic_payments([]) == ())
check(
    "empty schedule value", present_value(periods=[], amounts=[], period_rate=0.05) == 0
)
check(
    "end-period exact rational benchmark",
    close(pv([(1, 100), (2, 120)], 0.1), float(Fraction(23000, 121))),
)
check(
    "earlier exact rational benchmark",
    close(pv([(0, 100), (1, 120)], 0.1), float(Fraction(2300, 11))),
)
check("time-zero payment", pv([(0, -100)], 0.1) == -100)
check(
    "added time-zero contribution",
    close(pv([(0, 50), (1, 100), (2, 120)], 0.1) - pv([(1, 100), (2, 120)], 0.1), 50),
)
check(
    "duplicate dates retained",
    dated_payments(periods=[1, 1, 2], amounts=[100, -5, 120])
    == ((1, 100.0), (1, -5.0), (2, 120.0)),
)
check(
    "identical records retained",
    dated_payments(periods=[1, 1], amounts=[100, 100]) == ((1, 100.0), (1, 100.0)),
)
check(
    "duplicate-date aggregation",
    close(pv([(1, 100), (1, -5), (2, 120)], 0.1), pv([(1, 95), (2, 120)], 0.1)),
)
check("irregular complete schedule", close(pv([(0, -100), (1, 5), (3, 120)], 0), 25))
check(
    "finite input generators",
    dated_payments(periods=(x for x in [1, 3]), amounts=(x for x in [10, 20]))
    == ((1, 10.0), (3, 20.0)),
)
check(
    "positional re-pairing changes schedule",
    not close(pv([(1, 100), (2, 120)], 0.1), pv([(2, 100), (1, 120)], 0.1)),
)
check("inclusive summation count", tuple(range(5)) == (0, 1, 2, 3, 4))
check(
    "sequence relabeling",
    tuple(enumerate([20, 30, 40], start=1)) == ((1, 20), (2, 30), (3, 40)),
)
check("record label differs from time", close(pv([(5, 100)], 0.1), 100 / 1.1**5))
check(
    "practice same-date aggregation",
    close(
        pv([(0, -100), (1, 20), (1, -5), (2, 110)], 0.05),
        pv([(0, -100), (1, 15), (2, 110)], 0.05),
    ),
)
check("multi-index period-one total", 2 * 10 + 1 * 20 == 40)
check("multi-index period-two total", 2 * 110 + 1 * 220 == 440)
check("multi-index zero-rate total", pv([(1, 40), (2, 440)], 0) == 480)
check(
    "wrong positional pairing example",
    sum(h * p for h, p in zip([2, 3], [20, 10])) == 70,
)
holdings = {"A": 2, "B": 3}
for items in permutations([("A", 10), ("B", 20)]):
    prices = dict(items)
    assert holdings.keys() == prices.keys()
    assert portfolio_value(holdings, prices) == 80
check("missing asset label detected", holdings.keys() != {"A": 10}.keys())
check("negative rate supported", close(pv([(1, 100)], -0.2), 125))
check("zero payment extreme horizon", pv([(2000, 0)], 1.0) == 0)
# Schedule-level scaling and timing shifts on moderate independent grids.
scenario_cases = 0
for count in range(6):
    amounts = [25 * (i + 1) * (-1 if i % 2 else 1) for i in range(count)]
    for first in [0, 1, 4]:
        records = periodic_payments(amounts, first_period=first)
        assert tuple(t for t, c in records) == tuple(range(first, first + count))
        assert tuple(c for t, c in records) == tuple(float(c) for c in amounts)
        for rate in [-0.02, 0.0, 0.05]:
            baseline = pv(records, rate)
            assert close(pv([(t, 2 * c) for t, c in records], rate), 2 * baseline)
            assert close(
                pv([(t + 1, c) for t, c in records], rate), baseline / (1 + rate)
            )
            exact = sum(
                (Fraction(c) / (1 + Fraction(str(rate))) ** t for t, c in records),
                Fraction(0),
            )
            assert close(baseline, float(exact))
            scenario_cases += 1
# Reordering whole records preserves the paired schedule, including repeated dates.
records = ((0, -100), (1, 20), (1, -5), (2, 110))
permutation_cases = 0
for order in permutations(records):
    assert close(pv(order, 0.05), pv(records, 0.05))
    permutation_cases += 1
invalid: list[tuple[Callable[[], object], type[Exception]]] = [
    (lambda: portfolio_value(holdings, {"A": 10}), ValueError),
    (lambda: portfolio_value(holdings, {"A": 10, "C": 20}), ValueError),
    (
        lambda: dated_payments(periods=iter([1, 2]), amounts=iter([10, 20, 30])),
        ValueError,
    ),
    (
        lambda: dated_payments(periods=iter([1, 2, 3]), amounts=iter([10, 20])),
        ValueError,
    ),
    (lambda: dated_payments(periods=[1, 2], amounts=[10]), ValueError),
    (lambda: dated_payments(periods=[1], amounts=[10, 20]), ValueError),
    (lambda: dated_payments(periods=[True], amounts=[10]), TypeError),
    (lambda: dated_payments(periods=[1.0], amounts=[10]), TypeError),
    (lambda: dated_payments(periods=[-1], amounts=[10]), ValueError),
    (lambda: dated_payments(periods=[1], amounts=[True]), TypeError),
    (lambda: dated_payments(periods=[1], amounts=["10"]), TypeError),
    (lambda: dated_payments(periods=[1], amounts=[float("nan")]), ValueError),
    (lambda: dated_payments(periods=[1], amounts=[inf]), ValueError),
    (lambda: dated_payments(periods=[1], amounts=[10**1000]), ValueError),
    (lambda: periodic_payments([], first_period=-1), ValueError),
    (lambda: periodic_payments([], first_period=True), TypeError),
    (lambda: periodic_payments([], first_period=1.5), TypeError),
    (lambda: present_value(periods=[], amounts=[], period_rate=-1), ValueError),
    (
        lambda: present_value(periods=[], amounts=[], period_rate=float("nan")),
        ValueError,
    ),
    (lambda: present_value(periods=[], amounts=[], period_rate=True), TypeError),
    (lambda: pv([(2000, 1)], 1.0), ArithmeticError),
    (lambda: pv([(2000, 1)], -0.5), ArithmeticError),
    (lambda: pv([(1, 1e-308)], 1e308), ArithmeticError),
    (lambda: pv([(0, 1e308), (0, 1e308)], 0.0), ArithmeticError),
]
for operation, error in invalid:
    try:
        operation()
    except error:
        pass
    else:
        raise AssertionError(f"expected {error.__name__}")
# Strict zip detects length mismatch upon consumption, not upon construction.
iterator = zip([1, 2], [10], strict=True)
check("strict pairing first record", next(iterator) == (1, 10))
try:
    next(iterator)
except ValueError:
    pass
else:
    raise AssertionError("strict mismatch was not raised")
check("integer cancellation", pv([(0, 2**53 + 1), (0, -(2**53))], 0) == 1)
check(
    "large cancelling totals",
    all(
        pv(order, 0) == 1e308
        for order in permutations([(0, 1e308), (0, 1e308), (0, -1e308)])
    ),
)
check(
    "tiny rate over long horizon",
    isclose(pv([(10**16, 1)], 1e-16), exp(-1), rel_tol=1e-15),
)
for amount, change in [(1e300, 1.0), (1e-300, -0.5)]:
    target = float(Fraction(amount) / (1 + Fraction(change)) ** 1100)
    check("intermediate power range", pv([(1100, amount)], change) == target)
check(
    "time zero across rates",
    all(pv([(0, 50)], r) == 50 for r in (-0.99, 0.0, 0.1, 1e300)),
)
check(
    "irregular schedule nonzero rate",
    close(
        pv([(0, -100), (1, 5), (3, 120)], 0.1),
        float(-100 + Fraction(50, 11) + Fraction(120000, 1331)),
    ),
)
check(
    "same amounts different dates",
    close(pv([(2, 100), (1, 120)], 0.1), float(Fraction(23200, 121))),
)
module = Path(__file__).with_name("section_1_05.py")
lesson = next(module.parent.parent.glob("1.05-*.md")).read_text(encoding="utf-8")
check(
    "manuscript listing",
    lesson.split("```python\n", 1)[1].split("```", 1)[0]
    == module.read_text(encoding="utf-8"),
)
capture = StringIO()
with localcontext() as caller, redirect_stdout(capture):
    caller.prec = 4
    caller.traps[FloatOperation] = caller.traps[Inexact] = True
    main()
check(
    "published output under strict caller traps",
    capture.getvalue()
    == lesson.split("Expected output:", 1)[1]
    .split("```text\n", 1)[1]
    .split("```", 1)[0],
)
check(
    "exact cancellation across dates",
    all(pv([(0, -1), (1, k)], k - 1) == 0 for k in (3, 7, 9, 11)),
)
check("tiny negative rate", isclose(pv([(10**16, 1)], -1e-16), exp(1), rel_tol=1e-15))
summary = {
    "reference_checks": len(names),
    "scenario_cases": scenario_cases,
    "record_permutations": permutation_cases,
    "asset_orderings": 2,
    "invalid_input_and_range_cases": len(invalid),
    "strict_iteration_failure": "PASS",
}
print("PASS: " + json.dumps(summary, sort_keys=True))
