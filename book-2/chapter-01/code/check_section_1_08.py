"""Truth-table, schema, finite-domain, and exact sign reference checks."""

from fractions import Fraction as Q
from itertools import product
import json
from collections.abc import Callable
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from typing import TypeGuard
from section_1_08 import (
    main,
    review_pairs,
    implies,
    supported_finite,
    review_checks,
    growth_inputs_report,
)

if not __debug__:
    raise RuntimeError("run without -O: assertions are required")

counts: dict[str, int] = {}


def count(category: str) -> None:
    counts[category] = counts.get(category, 0) + 1


for p, q in product([False, True], repeat=2):
    assert implies(p, q) == ((p, q) != (True, False))
    assert implies(p, q) == implies(not q, not p)
    assert (not (p and q)) == ((not p) or (not q))
    assert (not (p or q)) == ((not p) and (not q))
    assert ((p or q) and not (p and q)) == (p != q)
    assert implies(q, p) == implies(not p, not q)
    assert (implies(p, q) and implies(q, p)) == (p == q)
    count("boolean_rows")
for bits in product([False, True], repeat=3):
    names = ("a", "b", "c")
    r = review_checks(dict(zip(names, bits)), required=names)
    assert r["passed"] == (bits == (True, True, True))
    assert r["failed"] == tuple(n for n, b in zip(names, bits) if not b)
    assert (
        review_pairs(
            zip(reversed(names), reversed(bits), strict=True), required=list(names)
        )
        == r
    )
    count("checklist_rows")
for principal, rate, periods in product(
    [-1, 0, 1000, None, True, float("nan"), float("inf"), "100"],
    [-2, -1, -0.5, 0, 0.04, None, True, float("nan"), float("inf")],
    [-1, 0, 3, 3.0, True, None],
):

    def finite(x: object) -> TypeGuard[int | float]:
        return (
            (type(x) is int or type(x) is float) and x == x and abs(x) != float("inf")
        )

    expected = (
        finite(principal) and principal >= 0,
        finite(rate) and rate > -1,
        type(periods) is int and periods >= 0,
    )
    report = growth_inputs_report(
        principal=principal, period_rate=rate, periods=periods
    )
    assert tuple(report["conditions"].values()) == expected
    assert report["passed"] == all(expected)
    assert report["failed"] == tuple(
        key
        for key, ok in zip(
            ("principal_domain", "rate_domain", "period_domain"), expected, strict=True
        )
        if not ok
    )
    count("input_cases")
for amount, rate_value in product([Q(-100), Q(-1), Q(0), Q(1), Q(100)], repeat=2):
    interest = amount * rate_value
    assert implies(amount > 0 and rate_value > 0, interest > 0)
    if amount > 0:
        assert (interest > 0) == (rate_value > 0)
    count("exact_sign_cases")
assert Q(-100) * Q("-0.1") > 0
assert all([]) and not any([])
assert (not (float("nan") >= 0)) and not (float("nan") < 0)
truthy, empty = str(False), str()
assert (truthy and 7) == 7 and (empty or "fallback") == "fallback"
assert not supported_finite(10**10000)
assert supported_finite(0) and supported_finite(-1.5)
assert not supported_finite(False) and not supported_finite(None)
assert not all(x > 0 for x in [1, 0, 3]) and any(x <= 0 for x in [1, 0, 3])


class Label(str):
    pass


invalid: list[tuple[Callable[[], object], type[Exception]]] = [
    (lambda: review_pairs([("a", False), ("a", True)], required=("a",)), ValueError),
    (lambda: review_pairs([("a", True), ("a", True)], required=("a",)), ValueError),
    (lambda: review_pairs([], required=("a",)), ValueError),
    (lambda: review_pairs([(1, True)], required=("a",)), ValueError),
    (lambda: review_pairs([("a", "False")], required=("a",)), TypeError),
    (lambda: review_checks({Label("a"): True}, required=("a",)), ValueError),
    (lambda: implies(1, True), TypeError),
    (lambda: implies(True, "False"), TypeError),
    (lambda: review_checks({}, required=()), ValueError),
    (lambda: review_checks({}, required=("a",)), ValueError),
    (lambda: review_checks({"a": True, "b": True}, required=("a",)), ValueError),
    (lambda: review_checks({"a": True}, required=("a", "a")), ValueError),
    (lambda: review_checks({"a": True}, required="a"), ValueError),
    (lambda: review_checks({"": True}, required=("",)), ValueError),
    (lambda: review_checks({1: True}, required=(1,)), ValueError),
    (lambda: review_checks([], required=("a",)), TypeError),
]


def invalid_result(value: object) -> Callable[[], object]:
    return lambda: review_checks({"a": value}, required=("a",))


value: object
for value in [None, 1, "False", [], 0.0]:
    invalid.append((invalid_result(value), TypeError))
for operation, error in invalid:
    try:
        operation()
    except error:
        pass
    else:
        raise AssertionError(f"expected {error.__name__}")
    count("rejected_calls")
for length in range(5):
    for schedule in product((-1, 0, 1), repeat=length):
        assert (not all(x > 0 for x in schedule)) == any(x <= 0 for x in schedule)
        assert (not any(x < 0 for x in schedule)) == all(x >= 0 for x in schedule)
        count("quantifier_cases")
assert implies(False, True) and not implies(True, False)
assert growth_inputs_report(principal=500, period_rate=-1, periods=True)["failed"] == (
    "rate_domain",
    "period_domain",
)
assert growth_inputs_report(principal=10**10000, period_rate=0, periods=0)[
    "failed"
] == ("principal_domain",)
assert growth_inputs_report(principal=1, period_rate=0, periods=10**10000)["passed"]
module = Path(__file__).with_name("section_1_08.py")
lesson = next(module.parent.parent.glob("1.08-*.md")).read_text(encoding="utf-8")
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
