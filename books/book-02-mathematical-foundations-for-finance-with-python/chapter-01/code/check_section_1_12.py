"""Independent recurrence, repeated multiplication, timing, and domain checks."""

from fractions import Fraction as Q
from itertools import product
import json
from collections.abc import Callable
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from section_1_12 import main, rational, periodic_rate, compound_balance, present_value

if not __debug__:
    raise RuntimeError("run without -O: assertions required")
counts: dict[str, int] = {}


def count(name: str) -> None:
    counts[name] = counts.get(name, 0) + 1


for p, r, n in product(
    [Q(0), Q(1), Q(100)], [Q(-9, 10), Q(-1, 10), Q(0), Q(1, 10), Q(1)], [0, 1, 2, 5]
):
    reference = p
    for _ in range(n):
        reference = reference + reference * r
    actual = compound_balance(principal=p, period_rate=r, periods=n)
    assert actual == reference
    # Discounting a terminal balance recovers the principal exactly.
    terminal = [0] * n + [actual]
    assert present_value(cash_flows=terminal, period_rate=r)["total"] == p
    count("growth_cases")
for length in [1, 2, 3, 4]:
    for flows in product([-2, 0, 3], repeat=length):
        for r in [Q(-1, 2), Q(0), Q(1, 10)]:
            # Backward recurrence uses nested division rather than powers/sum.
            reference = Q(flows[-1])
            for cash in reversed(flows[:-1]):
                reference = Q(cash) + reference / (1 + r)
            result = present_value(cash_flows=flows, period_rate=r)
            assert result["total"] == reference
            assert result["discounted_terms"][0] == flows[0]
            assert len(result["discounted_terms"]) == length
            if r == 0:
                assert result["total"] == sum(flows)
            factor = Q(1)
            for cash_flow, term in zip(flows, result["discounted_terms"], strict=True):
                assert term * factor == cash_flow
                factor *= 1 + r
                count("term_checks")
            count("schedule_cases")
example: list[object] = [-100, 55, "60.5"]
before = example.copy()
report = present_value(cash_flows=example, period_rate="0.1")
assert example == before and report["total"] == 0
assert report["discounted_terms"] == (Q(-100), Q(50), Q(50))
assert present_value(cash_flows=(0, 0, 121), period_rate="0.1")["total"] == 100
assert present_value(cash_flows=(0, 121), period_rate="0.1")["total"] == 110
assert compound_balance(principal=200, period_rate="-0.1", periods=2) == 162
assert present_value(cash_flows=(-50, 55), period_rate="0.1")["total"] == 0
assert -(3**2) == -9 and (-3) ** 2 == 9 and (3 ^ 2) == 1
assert 2**3**2 == 512 and (2**3) ** 2 == 64
assert (1 + 2) / (3 + 3) == 0.5
assert rational("0.1") == Q(1, 10)
assert present_value(cash_flows=[0], period_rate=0)["total"] == 0
# A one-period shift preserves a zero total while changing each nonzero term.
shifted = present_value(cash_flows=[0, *example], period_rate="0.10")
assert report["total"] == shifted["total"] == 0
assert shifted["discounted_terms"][1:] != report["discounted_terms"]
assert shifted["discounted_terms"][1:] == tuple(
    t * Q(10, 11) for t in report["discounted_terms"]
)
assert compound_balance(principal=0, period_rate="0.1", periods=10000) == 0
assert compound_balance(principal=1, period_rate="-0.999", periods=2) == Q(1, 10**6)
assert present_value(cash_flows=(0, 0, "0.000001"), period_rate="-0.999")["total"] == 1
assert (100 * (1 + Q("0.10"))) ** 2 == 12100
assert 121 / (1 + Q("0.1")) ** 2 == 100
assert Q(121) / 1 + Q("0.1") ** 2 == Q("121.01")
assert -3 // 2 == -2
assert abs(Q("0.6") - Q("0.5")) <= Q("0.1")
invalid: list[tuple[Callable[[], object], type[Exception]]] = [
    (lambda: compound_balance(principal=0, period_rate=-1, periods=0), ValueError),
    (lambda: compound_balance(principal=0, period_rate=0, periods=True), TypeError),
    (lambda: present_value(cash_flows=(0, True), period_rate=0), TypeError),
    (lambda: present_value(cash_flows=(0, 0), period_rate=0.1), TypeError),
    (lambda: present_value(cash_flows=(0, "1/0"), period_rate=0), ZeroDivisionError),
    (lambda: rational(0.1), TypeError),
    (lambda: rational(True), TypeError),
    (lambda: rational(None), TypeError),
    (lambda: rational("NaN"), ValueError),
    (lambda: rational("1/0"), ZeroDivisionError),
    (lambda: periodic_rate(-1), ValueError),
    (lambda: periodic_rate(-2), ValueError),
    (lambda: compound_balance(principal=-1, period_rate=0, periods=1), ValueError),
    (lambda: compound_balance(principal=1, period_rate=0, periods=-1), ValueError),
    (lambda: compound_balance(principal=1, period_rate=0, periods=True), TypeError),
    (lambda: compound_balance(principal=1, period_rate=0, periods=2.0), TypeError),
    (lambda: present_value(cash_flows=[], period_rate=0), ValueError),
    (lambda: present_value(cash_flows=(), period_rate=0), ValueError),
    (lambda: present_value(cash_flows="100", period_rate=0), TypeError),
    (lambda: present_value(cash_flows=(x for x in [0]), period_rate=0), TypeError),
    (lambda: present_value(cash_flows=(0, None), period_rate=0), TypeError),
    (lambda: present_value(cash_flows=(0, 1), period_rate=-1), ValueError),
]
for operation, error in invalid:
    try:
        operation()
    except error:
        pass
    else:
        raise AssertionError(f"expected {error.__name__}")
    count("rejected_calls")
module = Path(__file__).with_name("section_1_12.py")
lesson = next(module.parent.parent.glob("1.12-*.md")).read_text(encoding="utf-8")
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
