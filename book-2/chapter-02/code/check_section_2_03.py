"""Rational domains, determinant classification, original substitution, fee branches."""

from fractions import Fraction as Q
from itertools import product
import json
from collections.abc import Callable
from section_2_03 import rational, solve_ratio, principal_for_fee_target

if not __debug__:
    raise RuntimeError("run without -O: assertions required")
counts: dict[str, int] = {}


def count(name: str) -> None:
    counts[name] = counts.get(name, 0) + 1


for a, b, c, d, t in product([-2, 0, 2], repeat=5):
    result = solve_ratio(a=a, b=b, c=c, d=d, target=t)
    empty = c == 0 and d == 0
    assert result["domain_empty"] == empty
    assert result["excluded"] == (() if c == 0 else (Q(-d, c),))
    # Independent classification from constant versus nonconstant fractional maps.
    if empty:
        expected = "none"
    elif a * d - b * c == 0:
        constant = Q(a, c) if c else Q(b, d)
        expected = "all" if t == constant else "none"
    else:
        expected = "none" if c and t == Q(a, c) else "unique"
    assert result["kind"] == expected, (a, b, c, d, t, result)
    if expected == "unique":
        x = result["solution"]
        assert x is not None
        assert c * x + d != 0
        assert (a * x + b) / (c * x + d) == t and result["residual"] == 0
    else:
        assert result["solution"] is None and result["residual"] is None
    for x in [Q(-3), Q(-1), Q(0), Q(1), Q(3)]:
        defined = (c * x + d) != 0
        direct = defined and (a * x + b) / (c * x + d) == t
        classified = defined and (
            expected == "all" or (expected == "unique" and x == result["solution"])
        )
        assert direct == classified
        count("original_membership_cases")
    count("ratio_classification_cases")
for F, k, q in product(
    [Q(0), Q(1), Q(6)],
    [Q(0), Q(1, 100), Q(1, 50)],
    [Q(0), Q(1, 200), Q(1, 100), Q(1, 40)],
):
    fee = principal_for_fee_target(fixed_fee=F, fee_rate=k, target_fraction=q)
    if F == 0:
        assert fee["kind"] == ("all" if q == k else "none")
        assert fee["admissible"] == (q == k)
        if q != k:
            assert (
                fee["candidate"] == 0 and fee["reason"] == "candidate_at_removable_hole"
            )
    elif q == k:
        assert fee["kind"] == "none" and not fee["admissible"]
    else:
        p = fee["solution"]
        assert p is not None
        assert fee["kind"] == "unique" and (F + k * p) / p == q
        assert fee["admissible"] == (q > k)
    for p in [Q(-10), Q(-1), Q(0), Q(1), Q(10)]:
        direct = p > 0 and (F + k * p) / p == q
        classified = (
            p > 0
            and fee["admissible"]
            and (fee["kind"] == "all" or p == fee["solution"])
        )
        assert direct == classified
    count("fee_target_cases")
# Explicit excluded roots, an identity on a punctured domain, and empty domain.
hole = solve_ratio(a=1, b=-1, c=1, d=-1, target=0)
assert hole["candidate"] == 1 and hole["kind"] == "none" and hole["residual"] is None
identity = solve_ratio(a=1, b=-1, c=1, d=-1, target=1)
assert identity["kind"] == "all" and identity["excluded"] == (Q(1),)
assert solve_ratio(a=0, b=0, c=0, d=0, target=0)["domain_empty"]
for integer in range(-5, 6):
    if integer in (0, -3):
        continue
    x = Q(integer)
    assert 1 / x + 2 / (x + 3) == (3 * x + 3) / (x * (x + 3))
    count("common_denominator_cases")
# Practice calculations and denominator-clearing diagnostics.
assert Q(1, 3) + Q(2, 6) == Q(2, 3)
practice = solve_ratio(a=3, b=2, c=1, d=-2, target=4)
root = practice["solution"]
assert root is not None and root not in practice["excluded"]
assert (3 * root + 2) / (root - 2) == 4 and root == 10
assert 4**2 - 16 == 8 * (4 - 4)  # cleared candidate, original denominator remains zero
assert (Q(6) + Q(".01") * 400) / 400 == Q(".025")
assert (
    principal_for_fee_target(fixed_fee=6, fee_rate=".01", target_fraction=".025")[
        "solution"
    ]
    == 400
)
assert (
    principal_for_fee_target(fixed_fee=6, fee_rate=".01", target_fraction=".005")[
        "solution"
    ]
    == -1200
)
assert not principal_for_fee_target(
    fixed_fee=6, fee_rate=".01", target_fraction=".005"
)["admissible"]
assert (
    principal_for_fee_target(fixed_fee=0, fee_rate=".02", target_fraction=".03")["kind"]
    == "none"
)
# At a hole both linear terms vanish. At a pole no finite target
# can make the denominator zero at a cleared root.
for location, level in product([Q(-2), Q(0), Q(2, 3)], [Q(-1), Q(0), Q(3, 2)]):
    for shift in (0, 1):
        removable = solve_ratio(
            a=level, b=-level * location, c=1, d=-location, target=level + shift
        )
        assert removable["excluded"] == (location,) and removable["solution"] is None
        if shift:
            assert (
                removable["candidate"] == location
                and removable["reason"] == "candidate_at_removable_hole"
            )
            assert removable["kind"] == "none" and removable["residual"] is None
        else:
            assert removable["kind"] == "all"
        pole = solve_ratio(
            a=level, b=1 - level * location, c=1, d=-location, target=level + shift
        )
        assert pole["excluded"] == (location,)
        if shift:
            assert pole["solution"] == location + 1 and pole["residual"] == 0
        else:
            assert pole["kind"] == "none" and pole["candidate"] is None
        count("hole_pole_pairs")
# Resolve tiny positive and negative differences without a tolerance.
for sign in (-1, 1):
    near = principal_for_fee_target(
        fixed_fee=6, fee_rate=Q(1, 100), target_fraction=Q(1, 100) + Q(sign, 10**30)
    )
    assert near["solution"] == sign * 6 * 10**30 and near["admissible"] == (sign > 0)
    count("near_target_cases")
for value in range(-5, 6):
    if value != 4:
        assert Q(value**2 - 16, value - 4) == value + 4 != 8
        count("factored_cases")
assert (
    principal_for_fee_target(fixed_fee=6, fee_rate=".01", target_fraction=".01")["kind"]
    == "none"
)
assert (
    principal_for_fee_target(fixed_fee=0, fee_rate=".02", target_fraction=".02")["kind"]
    == "all"
)
assert (
    principal_for_fee_target(fixed_fee=5, fee_rate=".01", target_fraction=".0101")[
        "solution"
    ]
    == 50000
)
invalid: list[tuple[Callable[[], object], type[Exception]]] = [
    (lambda: solve_ratio(a=0, b=0, c=0, d=0, target=False), TypeError),
    (
        lambda: principal_for_fee_target(fixed_fee=0, fee_rate=0, target_fraction=True),
        TypeError,
    ),
    (lambda: rational(0.01), TypeError),
    (lambda: rational(True), TypeError),
    (lambda: rational(None), TypeError),
    (lambda: rational("NaN"), ValueError),
    (lambda: rational("1/0"), ZeroDivisionError),
    (lambda: solve_ratio(a=True, b=0, c=1, d=0, target=1), TypeError),
    (
        lambda: principal_for_fee_target(fixed_fee=-1, fee_rate=0, target_fraction=0),
        ValueError,
    ),
    (
        lambda: principal_for_fee_target(fixed_fee=0, fee_rate=-1, target_fraction=0),
        ValueError,
    ),
    (
        lambda: principal_for_fee_target(fixed_fee=0, fee_rate=0, target_fraction=-1),
        ValueError,
    ),
    (
        lambda: principal_for_fee_target(fixed_fee=0, fee_rate=0.01, target_fraction=0),
        TypeError,
    ),
]
for operation, error in invalid:
    try:
        operation()
    except error:
        pass
    else:
        raise AssertionError(f"expected {error.__name__}")
    count("rejected_calls")
print("PASS: " + json.dumps(counts, sort_keys=True))
