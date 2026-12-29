"""Known values, fixed-input comparisons, identifiability, and interface checks."""

from fractions import Fraction
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from typing import Any
from collections.abc import Callable
from math import isclose
import json
from section_1_03 import (
    Assumptions,
    main,
    annual_value,
    rate_scenarios,
    BASIS_POINTS_PER_UNIT,
)

if not __debug__:
    raise RuntimeError("run without -O: assertions are required")

names: list[str] = []


def check(name: str, condition: bool) -> None:
    assert condition, name
    names.append(name)


def close(a: float, b: float) -> bool:
    return isclose(a, b, rel_tol=1e-12, abs_tol=1e-10)


assumptions: Assumptions = {"principal": 1000.0, "years": 2}
snapshot = assumptions.copy()
rates = [0.0, 0.03, 0.05]
rows = rate_scenarios(**assumptions, rates=rates)
check(
    "known rate table",
    len(rows) == 3
    and all(
        close(v, e) for (_, v), e in zip(rows, [1000, 1060.9, 1102.5], strict=True)
    ),
)
check("fixed assumptions preserved", assumptions == snapshot)
check("input rate list preserved", rates == [0, 0.03, 0.05])
check("rate labels aligned", tuple(r for r, v in rows) == tuple(rates))
check("empty scenarios", rate_scenarios(principal=1000, years=2, rates=[]) == ())
# Empty lists do not trigger row-level parameter validation, as documented.
check(
    "empty-list validation scope",
    rate_scenarios(principal=-1, years=-1, rates=[]) == (),
)
duplicates = rate_scenarios(**assumptions, rates=[0.05, 0, 0.05])
check(
    "duplicates and order retained",
    tuple(r for r, v in duplicates) == (0.05, 0, 0.05)
    and close(duplicates[0][1], duplicates[2][1]),
)
generated = rate_scenarios(**assumptions, rates=(r for r in [0.05, 0]))
check("finite iterator accepted", len(generated) == 2 and generated[0][0] == 0.05)
check(
    "negative rate example",
    close(annual_value(principal=1000, annual_effective_rate=-0.02, years=2), 960.4),
)
check(
    "principal exercise",
    all(
        close(annual_value(principal=p, annual_effective_rate=0.05, years=2), e)
        for p, e in [(500, 551.25), (1000, 1102.5), (2000, 2205)]
    ),
)
check(
    "time exercise",
    all(
        close(annual_value(principal=1000, annual_effective_rate=0.05, years=n), e)
        for n, e in [(0, 1000), (1, 1050), (2, 1102.5), (3, 1157.625)]
    ),
)
check(
    "basis-point conversion",
    BASIS_POINTS_PER_UNIT == 10000 and 50 / BASIS_POINTS_PER_UNIT == 0.005,
)
check("one-year implied rate", close(110 / 100 - 1, 0.1))
check("target principal", close(1210 / (1.1**2), 1000))
check(
    "exercise finite change",
    close(
        annual_value(principal=500, annual_effective_rate=0.045, years=2)
        - annual_value(principal=500, annual_effective_rate=0.04, years=2),
        5.2125,
    ),
)
# Exact rational arithmetic supplies an independent benchmark for the finite change.
P, r, shift = Fraction(500), Fraction("0.04"), Fraction("0.005")
check(
    "independent exact difference",
    P * ((1 + r + shift) ** 2 - (1 + r) ** 2) == Fraction("5.2125"),
)
old = annual_value(principal=1000, annual_effective_rate=0.05, years=2)
new = annual_value(principal=2000, annual_effective_rate=0.06, years=2)
p_first = annual_value(principal=2000, annual_effective_rate=0.05, years=2)
r_first = annual_value(principal=1000, annual_effective_rate=0.06, years=2)
check("joint move total", close(new - old, 1144.7))
check(
    "principal-first contributions",
    close(p_first - old, 1102.5) and close(new - p_first, 42.2),
)
check(
    "rate-first contributions",
    close(r_first - old, 21.1) and close(new - r_first, 1123.6),
)
check(
    "both paths reconcile",
    close((p_first - old) + (new - p_first), (r_first - old) + (new - r_first)),
)
# Independent recurrence, linear scaling, and zero-principal/horizon information.
scenarios = 0
for principal in [0.0, 1.0, 500.0, 1000.0]:
    for rate in [-0.2, 0.0, 0.04, 0.1]:
        for years in [0, 1, 2, 5]:
            value = annual_value(
                principal=principal, annual_effective_rate=rate, years=years
            )
            iterative = principal
            for _ in range(years):
                iterative *= 1 + rate
            assert close(value, iterative)
            doubled = annual_value(
                principal=2 * principal, annual_effective_rate=rate, years=years
            )
            assert close(doubled, 2 * value)
            scenarios += 1
check(
    "zero principal cannot identify rate",
    all(
        annual_value(principal=0, annual_effective_rate=r, years=2) == 0
        for r in [-0.2, 0, 0.1]
    ),
)
check(
    "zero horizon cannot identify rate",
    all(
        annual_value(principal=1000, annual_effective_rate=r, years=0) == 1000
        for r in [-0.2, 0, 0.1]
    ),
)
finite_moves = 0
for principal in [100, 500, 1000]:
    for rate in [-0.02, 0, 0.04, 0.1]:
        for h in [-0.01, 0.005, 0.01]:
            base = annual_value(
                principal=principal, annual_effective_rate=rate, years=2
            )
            moved = annual_value(
                principal=principal, annual_effective_rate=rate + h, years=2
            )
            assert close(moved - base, principal * (2 * (1 + rate) * h + h * h))
            finite_moves += 1
invalid: list[tuple[dict[str, Any], type[Exception]]] = [
    ({"principal": -1, "annual_effective_rate": 0.05, "years": 2}, ValueError),
    ({"principal": 100, "annual_effective_rate": -1, "years": 2}, ValueError),
    ({"principal": 100, "annual_effective_rate": 0.05, "years": -1}, ValueError),
    ({"principal": True, "annual_effective_rate": 0.05, "years": 2}, TypeError),
    ({"principal": 100, "annual_effective_rate": True, "years": 2}, TypeError),
    ({"principal": 100, "annual_effective_rate": 0.05, "years": True}, TypeError),
    ({"principal": 100, "annual_effective_rate": 0.05, "years": 1.5}, TypeError),
    ({"principal": 100, "annual_effective_rate": float("nan"), "years": 2}, ValueError),
    (
        {"principal": float("inf"), "annual_effective_rate": 0.05, "years": 2},
        ValueError,
    ),
    ({"principal": 100, "annual_effective_rate": "0.05", "years": 2}, TypeError),
]
for args, error in invalid:
    try:
        annual_value(**args)
    except error:
        pass
    else:
        raise AssertionError(f"expected {error.__name__} for {args}")
try:
    rate_scenarios(**assumptions, rates=[0.05, -1])
except ValueError:
    pass
else:
    raise AssertionError("invalid mixed rate list returned a report")
try:
    invoke: Callable[..., float] = annual_value
    invoke(1000, 0.05, 2)
except TypeError:
    pass
else:
    raise AssertionError("positional arguments accepted")
check("interaction", close((new - p_first) - (r_first - old), 21.1))
check("relative change", Fraction(6, 100) / Fraction(5, 100) - 1 == Fraction(1, 5))
check(
    "time study",
    all(
        close(
            annual_value(principal=500, annual_effective_rate=0.04, years=n),
            float(500 * Fraction(26, 25) ** n),
        )
        for n in range(5)
    ),
)
check(
    "positive balance for admissible near-boundary rate",
    annual_value(principal=100, annual_effective_rate=-1.0 + 2**-53, years=1)
    == 100 * 2**-53,
)
check("one-year zero target excluded", 0 / 100 - 1 == -1)
check(
    "target substitution",
    close(annual_value(principal=1000, annual_effective_rate=0.1, years=2), 1210),
)
check(
    "no change at zero horizon",
    rate_scenarios(principal=500, years=0, rates=[0.01, 0.02])
    == ((0.01, 500), (0.02, 500)),
)
module = Path(__file__).with_name("section_1_03.py")
lesson = next(module.parent.parent.glob("1.03-*.md")).read_text(encoding="utf-8")
listing = lesson.split("```python\n", 1)[1].split("```", 1)[0]
check("listing matches source", listing == module.read_text(encoding="utf-8"))
sample = (
    lesson.split("Expected output:", 1)[1].split("```text\n", 1)[1].split("```", 1)[0]
)
capture = StringIO()
with redirect_stdout(capture):
    main()
check("published output", capture.getvalue() == sample)
for label, bad_rows in [
    ("missing rows", ()),
    ("truncated rows", rows[:2]),
    ("extra row", rows + rows[:1]),
    ("wrong rate", ((0.01, 1000.0),) + rows[1:]),
    ("wrong value", ((0.0, 999.0),) + rows[1:]),
]:
    with patch("section_1_03.rate_scenarios", return_value=bad_rows), redirect_stdout(
        StringIO()
    ):
        try:
            main()
        except (ValueError, AssertionError):
            names.append(label)
        else:
            raise AssertionError(label)
summary = {
    "reference_checks": len(names),
    "recurrence_and_scaling_scenarios": scenarios,
    "exact_finite_change_scenarios": finite_moves,
    "invalid_input_cases": len(invalid) + 2,
}
print("PASS: " + json.dumps(summary, sort_keys=True))
