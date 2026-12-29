"""Endpoint, set, product-domain, and coupled-feasibility checks."""

from fractions import Fraction
from collections.abc import Callable
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from typing import Any
from math import inf, nextafter
import json
from section_1_04 import (
    main,
    effective_rate_member,
    finite_float,
    interval_contains,
    discount_rate_member,
    growth_domain_member,
    long_only_pair_member,
)

if not __debug__:
    raise RuntimeError("run without -O: assertions are required")

names: list[str] = []


def check(name: str, condition: bool) -> None:
    assert condition, name
    names.append(name)


A, B, U = {"USD", "EUR"}, {"EUR", "JPY"}, {"USD", "EUR", "JPY"}
check("intersection", A & B == {"EUR"})
check("union", A | B == U)
check("difference", A - B == {"USD"})
check("relative complement", U - A == {"JPY"})
check("repetition does not change set", {1, 2, 2} == {2, 1})
check("closed endpoints", interval_contains(0, 0, 1) and interval_contains(1, 0, 1))
check(
    "open endpoints",
    not interval_contains(0, 0, 1, left_closed=False)
    and not interval_contains(1, 0, 1, right_closed=False),
)
check("closed singleton", interval_contains(1, 1, 1))
check(
    "half-open singleton empty",
    not interval_contains(1, 1, 1, left_closed=False)
    and not interval_contains(1, 1, 1, right_closed=False),
)
check("excluded rate boundary", not discount_rate_member(-1))
check("adjacent rate inside", discount_rate_member(nextafter(-1, inf)))
check("adjacent rate outside", not discount_rate_member(nextafter(-1, -inf)))
check("negative rate inside", discount_rate_member(-0.05))
check("adjacent weight outside", not interval_contains(nextafter(0, -inf), 0, 1))
check("adjacent weight inside", interval_contains(nextafter(0, inf), 0, 1))
check("adjacent upper outside", not interval_contains(nextafter(1, inf), 0, 1))
check(
    "valid pair endpoints", long_only_pair_member(0, 1) and long_only_pair_member(1, 0)
)
check("bounds not enough", not long_only_pair_member(0.8, 0.8))
check("sum not enough", not long_only_pair_member(1.1, -0.1))
check("strict component bounds despite tolerance", not long_only_pair_member(-1e-15, 1))
check("approximate budget accepted", long_only_pair_member(0.5, 0.5000000000005))
check(
    "zero-tolerance budget rejects discrepancy",
    not long_only_pair_member(0.5, 0.5000000000005, budget_tol=0),
)
check("valid negative rate growth triple", growth_domain_member(1000, -0.05, 2))
check("zero principal still validates rate", not growth_domain_member(0, -1, 2))
check(
    "complete-loss simple return",
    (0 - 100) / 100 == -1 and not discount_rate_member(-1),
)
check(
    "nonfinite observations excluded",
    all(finite_float(x) is None for x in [float("nan"), inf, -inf]),
)
check(
    "unsupported observation types excluded",
    all(
        finite_float(x) is None
        for x in [True, False, None, "0.5", complex(1), Fraction(1, 2)]
    ),
)
check("huge integer conversion excluded", finite_float(10**1000) is None)
check("original rate alias", discount_rate_member is effective_rate_member)
check(
    "distinct integer outside singleton", not interval_contains(2**53 + 1, 2**53, 2**53)
)
check(
    "mixed upper endpoint",
    interval_contains(2**53 + 1, float(2**53), 2**53 + 1, left_closed=False),
)
check(
    "distinct negative integers",
    not interval_contains(-(2**53) - 1, -(2**53), -(2**53)),
)
check(
    "half-open practice",
    interval_contains(-0.02, -0.02, 0.10, right_closed=False)
    and not interval_contains(0.10, -0.02, 0.10, right_closed=False),
)
check(
    "shared date belongs to one window",
    sum(interval_contains(1, k, k + 1, right_closed=False) for k in (0, 1)) == 1,
)
check(
    "rates",
    [effective_rate_member(v) for v in (-1.1, -1, -0.05, 0, 0.2, float("nan"), inf)]
    == [False, False, True, True, True, False, False],
)
check("fractional period excluded", not growth_domain_member(1, 0, 1.5))
check(
    "nonfinite weights",
    all(not long_only_pair_member(x, 0.5) for x in (inf, -inf, float("nan"))),
)
check("exact halves", long_only_pair_member(0.5, 0.5, budget_tol=0))
check(
    "decimal intentions differ from float values",
    not long_only_pair_member(0.1, 0.9, budget_tol=0),
)
for neighbour in (nextafter(0.5, 1), nextafter(0.5, 0)):
    gap = abs(neighbour - 0.5)
    check(
        "reject rounded sum at zero",
        not long_only_pair_member(0.5, neighbour, budget_tol=0),
    )
    check(
        "include exact tolerance", long_only_pair_member(0.5, neighbour, budget_tol=gap)
    )
    check(
        "exclude below tolerance",
        not long_only_pair_member(0.5, neighbour, budget_tol=nextafter(gap, 0)),
    )
module = Path(__file__).with_name("section_1_04.py")
lesson = next(module.parent.parent.glob("1.04-*.md")).read_text(encoding="utf-8")
check(
    "listing matches code",
    lesson.split("```python\n", 1)[1].split("```", 1)[0]
    == module.read_text(encoding="utf-8"),
)
capture = StringIO()
with redirect_stdout(capture):
    main()
check(
    "display output",
    capture.getvalue()
    == lesson.split("Expected output:", 1)[1]
    .split("```text\n", 1)[1]
    .split("```", 1)[0],
)
# Independent exact rational membership for four endpoint conventions.
interval_cases = 0
for left_closed in [False, True]:
    for right_closed in [False, True]:
        for x in [-0.1, 0.0, 0.25, 0.5, 0.75, 1.0, 1.1]:
            exact = Fraction(x)
            expected = (
                0 < exact < 1
                or exact == 0
                and left_closed
                or exact == 1
                and right_closed
            )
            assert (
                interval_contains(
                    x, 0, 1, left_closed=left_closed, right_closed=right_closed
                )
                == expected
            )
            interval_cases += 1
        for x in [0.5, 1.0, 1.5]:
            expected = x == 1 and left_closed and right_closed
            assert (
                interval_contains(
                    x, 1, 1, left_closed=left_closed, right_closed=right_closed
                )
                == expected
            )
            interval_cases += 1
# Product domain evaluated against explicitly listed admitted coordinate values.
growth_cases = 0
for principal in [-1, 0, 1000]:
    for rate in [-1, -0.1, 0, 0.05]:
        for periods in [-1, 0, 2, 2.0, True]:
            expected = (
                principal in [0, 1000]
                and rate in [-0.1, 0, 0.05]
                and type(periods) is int
                and periods in [0, 2]
            )
            assert growth_domain_member(principal, rate, periods) == expected
            growth_cases += 1
# Exact tenth-weight grid provides an independent finite feasibility benchmark.
pair_cases = 0
for i in range(-2, 13):
    for j in range(-2, 13):
        expected = (
            0 <= i <= 10 and 0 <= j <= 10 and Fraction(i, 10) + Fraction(j, 10) == 1
        )
        assert long_only_pair_member(i / 10, j / 10) == expected, (i, j)
        pair_cases += 1


def invalid_flags(**flags: Any) -> bool:
    return interval_contains(0.5, 0, 1, **flags)


invalid_config: list[tuple[Callable[[], bool], type[Exception]]] = [
    (lambda: interval_contains(2**53, 2**53 + 1, 2**53), ValueError),
    (lambda: interval_contains(0.5, 1, 0), ValueError),
    (lambda: interval_contains(0.5, -inf, 1), ValueError),
    (lambda: interval_contains(0.5, 0, inf), ValueError),
    (lambda: interval_contains(0.5, float("nan"), 1), ValueError),
    (lambda: interval_contains(0.5, False, 1), ValueError),
    (lambda: invalid_flags(left_closed=1), TypeError),
    (lambda: invalid_flags(right_closed="yes"), TypeError),
    (lambda: long_only_pair_member(0.5, 0.5, budget_tol=-1), ValueError),
    (lambda: long_only_pair_member(0.5, 0.5, budget_tol=float("nan")), ValueError),
    (lambda: long_only_pair_member(0.5, 0.5, budget_tol=inf), ValueError),
    (lambda: long_only_pair_member(0.5, 0.5, budget_tol=True), ValueError),
]
for operation, error in invalid_config:
    try:
        operation()
    except error:
        pass
    else:
        raise AssertionError(f"expected {error.__name__}")
# Worked examples with exact rationals instead of binary comparison thresholds.
for candidate in (-1.2, -1.0, nextafter(-1, inf), -0.5, 0.15, nextafter(0.15, inf)):
    admitted = effective_rate_member(candidate) and interval_contains(
        candidate, -1.2, 0.15
    )
    check("intersection", admitted == (-1 < Fraction(candidate) <= Fraction(3, 20)))
check("singleton practice", {x for x in [1, 2, 3] if x >= 2 and x <= 2} == {2})
check("empty practice", {x for x in [0, 1, 2, 3] if x >= 2 and x <= 1} == set())
summary = {
    "reference_checks": len(names),
    "interval_cases": interval_cases,
    "growth_domain_cases": growth_cases,
    "coupled_weight_cases": pair_cases,
    "invalid_configuration_cases": len(invalid_config),
}
print("PASS: " + json.dumps(summary, sort_keys=True))
