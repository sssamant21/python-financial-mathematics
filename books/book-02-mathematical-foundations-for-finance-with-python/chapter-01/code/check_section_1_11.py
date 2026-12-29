"""Direct accounting and independent feasible-bound reference checks."""

from fractions import Fraction as Q
from itertools import product
import json
from collections.abc import Callable
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from section_1_11 import main, rational, evaluate_transfer, minimum_transfer

if not __debug__:
    raise RuntimeError("run without -O: assertions required")
counts: dict[str, int] = {}


def count(name: str) -> None:
    counts[name] = counts.get(name, 0) + 1


base = dict(
    source=1000, destination=200, reserve=300, target=700, fixed_fee=5, fee_rate="0.01"
)
r = minimum_transfer(**base)
assert r["transfer"] == 500 and r["candidate_report"]["fee"] == 10
assert r["candidate_report"]["source_after"] == 490
assert r["candidate_report"]["destination_after"] == 700
assert minimum_transfer(**(base | {"target": 900}))["transfer"] is None
# Explicit no-action, fixed-fee boundary, and initially deficient source cases.
boundaries: list[tuple[dict[str, object], Q | None]] = [
    ({"target": 200}, Q(0)),
    ({"source": 300, "target": 200}, Q(0)),
    ({"source": 299, "target": 200}, None),
    ({"source": 810}, Q(500)),
    ({"source": "809.99"}, None),
    ({"source": 300, "fixed_fee": 0, "fee_rate": 0}, None),
]
for extra, expected_transfer in boundaries:
    assert minimum_transfer(**(base | extra))["transfer"] == expected_transfer
    count("boundary_cases")
for S, D, R, T, F, k in product(
    [0, 2, 5], [0, 2], [0, 2, 6], [0, 2, 4], [0, 1, 6], [Q(0), Q(1, 10)]
):
    p = dict(source=S, destination=D, reserve=R, target=T, fixed_fee=F, fee_rate=k)
    gap = max(Q(0), Q(T - D))
    upper = Q(S - R - F) / (1 + k)
    expected = (S >= R) if gap == 0 else gap <= upper
    result = minimum_transfer(**p)
    assert result["feasible"] == expected
    assert result["needed"] == gap
    assert result["transfer"] == (gap if expected else None)
    if expected:
        chosen = result["candidate_report"]
        assert chosen["source_after"] >= R and chosen["destination_after"] >= T
        if gap > 0:
            smaller = evaluate_transfer(transfer=gap / 2, **p)
            assert not smaller["checks"]["destination_target"]
    for x in [Q(0), Q(1, 2), Q(2), Q(5)]:
        report = evaluate_transfer(transfer=x, **p)
        expected_fee = Q(0) if x == 0 else F + k * x
        # Independent conservation identity and direct original constraints.
        assert report["fee"] == expected_fee
        assert report["source_debit"] == x + expected_fee
        assert report["source_after"] == S - x - expected_fee
        assert report["destination_after"] == D + x
        assert report["slacks"] == {
            "source_reserve": S - x - expected_fee - R,
            "destination_target": D + x - T,
        }
        assert (
            report["source_after"] + report["destination_after"] == S + D - expected_fee
        )
        direct = S - x - expected_fee >= R and D + x >= T
        assert report["feasible"] == direct
        assert report["checks"] == {
            "source_reserve": S - x - expected_fee >= R,
            "destination_target": D + x >= T,
        }
        if result["transfer"] is None:
            assert not direct
        count("proposal_cases")
    count("scenario_cases")
exercise = dict(
    source=800, destination=100, reserve=200, target=500, fixed_fee=4, fee_rate="0.02"
)
worked = minimum_transfer(**exercise)["candidate_report"]
assert (
    worked["transfer"] == 400
    and worked["fee"] == 12
    and worked["source_after"] == 388
    and worked["destination_after"] == 500
)
assert minimum_transfer(**(exercise | {"target": 700}))["transfer"] is None
invalid: list[tuple[Callable[[], object], type[Exception]]] = [
    (
        lambda: minimum_transfer(**{k: v for k, v in base.items() if k != "reserve"}),
        TypeError,
    ),
    (lambda: minimum_transfer(**base, unexpected=0), TypeError),
    (lambda: evaluate_transfer(transfer=True, **base), TypeError),
    (lambda: minimum_transfer(**(base | {"fee_rate": 0.01})), TypeError),
    (lambda: rational(0.01), TypeError),
    (lambda: rational(True), TypeError),
    (lambda: rational(None), TypeError),
    (lambda: rational("NaN"), ValueError),
    (lambda: rational("1/0"), ZeroDivisionError),
    (lambda: evaluate_transfer(transfer=-1, **base), ValueError),
]


def negative_input(key: str) -> Callable[[], object]:
    return lambda: minimum_transfer(**(base | {key: -1}))


for key in base:
    invalid.append((negative_input(key), ValueError))
invalid.append((lambda: minimum_transfer(**(base | {"source": None})), TypeError))
for operation, error in invalid:
    try:
        operation()
    except error:
        pass
    else:
        raise AssertionError(f"expected {error.__name__}")
    count("rejected_calls")
# Exact thresholds and one rational step on either side.
step = Q(1, 10**30)
for upper, inputs in [(Q(69500, 101), base), (Q(29800, 51), exercise)]:
    for change in (-step, Q(0), step):
        proposal = upper + change
        decision = minimum_transfer(
            **(inputs | {"target": Q(str(inputs["destination"])) + proposal})
        )
        assert decision["needed"] == proposal
        assert decision["feasible"] == (change <= 0)
        assert decision["transfer"] == (proposal if change <= 0 else None)
        assert decision["candidate_report"]["slacks"]["source_reserve"] == -change * (
            1 + Q(str(inputs["fee_rate"]))
        )
        count("threshold_cases")
assert (
    minimum_transfer(**(exercise | {"target": 700}))["candidate_report"]["slacks"][
        "source_reserve"
    ]
    == -16
)
assert (
    minimum_transfer(**(base | {"target": 900}))["candidate_report"]["slacks"][
        "source_reserve"
    ]
    == -12
)
assert evaluate_transfer(**base, transfer=step)["fee"] == 5 + step / 100
assert evaluate_transfer(**base, transfer=0)["fee"] == 0
for needed in (250 - step, Q(250), 250 + step):
    bounded = minimum_transfer(**(base | {"target": 200 + needed}))
    assert bounded["feasible"]
    at_cap = evaluate_transfer(**(base | {"target": 200 + needed}), transfer=250)
    assert (bounded["needed"] <= 250) == at_cap["feasible"] == (needed <= 250)
    count("cap_examples")
module = Path(__file__).with_name("section_1_11.py")
lesson = next(module.parent.parent.glob("1.11-*.md")).read_text(encoding="utf-8")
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
