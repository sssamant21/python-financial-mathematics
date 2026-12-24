"""Exact comparison identities, witness validity, and domain checks."""

from fractions import Fraction as Q
from itertools import combinations, product
import json
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from collections.abc import Callable, Iterable
from section_1_09 import main, rational, fee_metrics, search_pairs

if not __debug__:
    raise RuntimeError("run without -O: assertions are required")
counts: dict[str, int] = {}


def count(name: str) -> None:
    counts[name] = counts.get(name, 0) + 1


assert rational("0.01") == Q(1, 100)
assert fee_metrics(amount=100, fixed_fee=5, fee_rate="0.01") == {
    "total": Q(6),
    "effective": Q(3, 50),
}
assert fee_metrics(amount=300, fixed_fee=3, fee_rate="0.02") == {
    "total": Q(9),
    "effective": Q(3, 100),
}
xs = (Q(1, 2), Q(1), Q(100), Q(200))
for F, k in product([Q(0), Q(1, 2), Q(5)], [Q(0), Q(1, 100), Q(1)]):
    for a, b in combinations(xs, 2):
        ma = fee_metrics(amount=a, fixed_fee=F, fee_rate=k)
        mb = fee_metrics(amount=b, fixed_fee=F, fee_rate=k)
        assert ma["effective"] - mb["effective"] == F * (b - a) / (a * b)
        assert mb["total"] - ma["total"] == k * (b - a)
        assert (mb["effective"] < ma["effective"]) == (F > 0)
        assert (mb["total"] > ma["total"]) == (k > 0)
        assert mb["effective"] <= ma["effective"]
        count("exact_pair_cases")
    for claim in ["effective_nonincreasing", "effective_strictly_decreasing"]:
        r = search_pairs(amounts=xs, fixed_fee=F, fee_rate=k, claim=claim)
        assert r["pairs_checked"] == 6
        assert (r["amounts"], r["fixed_fee"], r["fee_rate"], r["claim"]) == (
            xs,
            F,
            k,
            claim,
        )
        expected_failure = claim == "effective_strictly_decreasing" and F == 0
        assert (r["counterexample"] is not None) == expected_failure
        if expected_failure:
            w = r["counterexample"]
            assert w is not None
            assert w["a"] == xs[0] and w["b"] == xs[1] and 0 < w["a"] < w["b"]
            assert w["effective_a"] == w["effective_b"] == k
        count("search_cases")
# A positive total-fee difference coexists with a negative effective-rate difference.
small = fee_metrics(amount=100, fixed_fee=5, fee_rate="0.01")
large = fee_metrics(amount=200, fixed_fee=5, fee_rate="0.01")
assert large["total"] > small["total"] and large["effective"] < small["effective"]


def run(
    amounts: Iterable[object],
    fixed_fee: int = 0,
    claim: str = "effective_nonincreasing",
) -> None:
    search_pairs(amounts=amounts, fixed_fee=fixed_fee, fee_rate=".01", claim=claim)


invalid: list[tuple[Callable[[], object], type[Exception]]] = [
    (lambda: rational(0.01), TypeError),
    (lambda: rational(True), TypeError),
    (lambda: rational(None), TypeError),
    (lambda: rational("NaN"), ValueError),
    (lambda: rational("1/0"), ZeroDivisionError),
    (lambda: fee_metrics(amount=0, fixed_fee=0, fee_rate=0), ValueError),
    (lambda: fee_metrics(amount=-1, fixed_fee=0, fee_rate=0), ValueError),
    (lambda: fee_metrics(amount=1, fixed_fee=-1, fee_rate=0), ValueError),
    (lambda: fee_metrics(amount=1, fixed_fee=0, fee_rate=-1), ValueError),
]


def reject_amounts(values: Iterable[object]) -> Callable[[], object]:
    return lambda: run(values)


for amounts in [(), (1,), (0, 1), (2, 1), (1, 1), ("1/2", "0.50")]:
    invalid.append((reject_amounts(amounts), ValueError))
bad_collections: list[Iterable[object]] = [
    "12",
    b"12",
    bytearray(b"12"),
    memoryview(b"12"),
    {1, 2},
    {1: 100, 2: 200},
]
for values in bad_collections:
    invalid.append((reject_amounts(values), TypeError))
invalid.append((lambda: run((100, 200), claim="unknown"), ValueError))
invalid.append((lambda: run((100, 200), fixed_fee=-1), ValueError))
invalid.append((lambda: run((100, True)), TypeError))
for operation, error in invalid:
    try:
        operation()
    except error:
        pass
    else:
        raise AssertionError(f"expected {error.__name__}")
    count("rejected_calls")
for size in range(2, 13):
    candidates = tuple(range(1, size + 1))
    for fixed in (0, 1):
        report = search_pairs(
            amounts=iter(candidates),
            fixed_fee=fixed,
            fee_rate="0.01",
            claim="effective_strictly_decreasing",
        )
        assert report["pairs_checked"] == size * (size - 1) // 2
        assert report["amounts"] == candidates
        assert (report["counterexample"] is None) == (fixed > 0)
        count("iterator_searches")
assert fee_metrics(amount=100, fixed_fee=3, fee_rate="0.02") == {
    "total": 5,
    "effective": Q(1, 20),
}
assert (
    fee_metrics(amount=100, fixed_fee=0, fee_rate=".01")["effective"]
    < fee_metrics(amount=200, fixed_fee=0, fee_rate=".02")["effective"]
)
assert (
    search_pairs(
        amounts=(1, 2),
        fixed_fee="1e-50",
        fee_rate=1,
        claim="effective_strictly_decreasing",
    )["counterexample"]
    is None
)
module = Path(__file__).with_name("section_1_09.py")
lesson = next(module.parent.parent.glob("1.09-*.md")).read_text(encoding="utf-8")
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
