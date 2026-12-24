"""Original inequality membership, exact boundaries, and interval intersections."""

from fractions import Fraction as Q
from itertools import product
import json
from collections.abc import Callable
from section_2_06 import (
    rational,
    interval,
    contains,
    intersect,
    linear_upper,
    absolute_band,
    display,
)

if not __debug__:
    raise RuntimeError("run without -O: assertions required")
counts: dict[str, int] = {}


def count(name: str) -> None:
    counts[name] = counts.get(name, 0) + 1


probes = [Q(-3), Q(-2), Q(-1), Q(-1, 2), Q(0), Q(1, 2), Q(1), Q(2), Q(3)]
for a, b, limit, strict in product([-2, 0, 2], [-1, 0, 1], [-1, 0, 1], [False, True]):
    region = linear_upper(coefficient=a, constant=b, limit=limit, strict=strict)
    for x in probes:
        direct = (a * x + b < limit) if strict else (a * x + b <= limit)
        assert contains(region, x) == direct
        count("linear_membership_cases")
    if a:
        boundary = Q(limit - b, a)
        assert contains(region, boundary) == (not strict)
        assert contains(region, boundary - Q(1, 100)) == (a > 0)
        assert contains(region, boundary + Q(1, 100)) == (a < 0)
    count("linear_solutions")
for a, b, width, strict in product(
    [-2, 0, 2], [-2, 0, 2], [-1, 0, 1, 2], [False, True]
):
    region = absolute_band(coefficient=a, constant=b, threshold=width, strict=strict)
    for x in probes:
        direct = (abs(a * x + b) < width) if strict else (abs(a * x + b) <= width)
        assert contains(region, x) == direct
        count("absolute_membership_cases")
    if a and width >= 0:
        for endpoint in [Q(-width - b, a), Q(width - b, a)]:
            assert contains(region, endpoint) == (not strict)
    count("absolute_solutions")
regions = [
    None,
    interval(),
    interval(0, 1),
    interval(0, 1, left_closed=False),
    interval(0, 1, right_closed=False),
    interval(-1, 0, right_closed=False),
    interval(0, 0),
    interval(1, 2),
    interval(lower=0),
    interval(upper=0),
]
for left, right in product(regions, repeat=2):
    result = intersect(left, right)
    assert result == intersect(right, left)
    for x in probes:
        assert contains(result, x) == (contains(left, x) and contains(right, x))
        count("intersection_membership_cases")
    count("intersection_pairs")
assert intersect(interval(0, 1), interval(1, 2)) == interval(1, 1)
assert intersect(interval(0, 1, right_closed=False), interval(1, 2)) is None
assert interval(2, 1) is None and interval(0, 0, left_closed=False) is None
whole = interval()
assert whole is not None and not whole["left_closed"] and not whole["right_closed"]
assert display(whole) == "(-inf, +inf)" and display(None) == "empty"
assert absolute_band(coefficient=0, constant=0, threshold=0) == interval()
assert absolute_band(coefficient=0, constant=0, threshold=0, strict=True) is None
weights = absolute_band(coefficient=1, constant="-.5", threshold=".1")
cap = linear_upper(coefficient=1, constant=0, limit=".55", strict=True)
feasible = intersect(intersect(weights, interval(0, 1)), cap)
assert feasible == interval("0.4", "0.55", right_closed=False)
for w in map(Q, [".3999", ".4", ".5", ".5499", ".55", ".6"]):
    assert contains(feasible, w) == (
        0 <= w <= 1 and abs(w - Q(".5")) <= Q(".1") and w < Q(".55")
    )
    count("weight_boundary_cases")
# Known sign-derived regions cross-checked against original expressions.
profit = interval(20, 80)
positive_capped = interval(20, 60, left_closed=False)
for q in list(map(Q, range(-1, 122))) + [
    Q("19.99"),
    Q("20.01"),
    Q("79.99"),
    Q("80.01"),
]:
    pi = -Q(".1") * q * q + 10 * q - 160
    assert contains(profit, q) == (pi >= 0)
    assert contains(positive_capped, q) == (
        pi > 0 and q >= 0 and 12 - Q(".1") * q >= 0 and q <= 60
    )
    count("profit_sign_cases")
for x in map(lambda n: Q(n, 2), range(-10, 16)):
    union = contains(interval(upper=2), x) or contains(
        interval(lower=5, left_closed=False), x
    )
    if x == 5:
        assert not union
    else:
        assert union == ((x - 2) / (x - 5) >= 0)
    count("rational_sign_cases")
# Exercise endpoints and empty/singleton policy intersections.
assert intersect(
    linear_upper(coefficient=-3, constant=5, limit=11, strict=True), interval(lower=0)
) == interval(lower=0)
assert intersect(
    absolute_band(coefficient=2, constant=-6, threshold=4),
    interval(upper=4, right_closed=False),
) == interval(1, 4, right_closed=False)
policy = intersect(
    absolute_band(coefficient=1, constant="-.6", threshold=".15"), interval(0, ".7")
)
assert policy == interval(".45", ".7")
assert intersect(policy, interval(lower=".7", left_closed=False)) is None
assert intersect(policy, interval(lower=".7")) == interval(".7", ".7")
# Complements of closed and open bands, including negative and zero thresholds.
for a, b, width, strict, x in product(
    [-2, 0, 2], [-2, 0, 2], [-1, 0, 1, 2], [False, True], probes
):
    inside = absolute_band(coefficient=a, constant=b, threshold=width, strict=strict)
    outside = abs(a * x + b) >= width if strict else abs(a * x + b) > width
    assert (not contains(inside, x)) == outside
    count("outside_band_cases")
# A shared endpoint survives only when both intervals include it.
for closed_left, closed_right in product([False, True], repeat=2):
    half = Q(1, 2)
    touching = intersect(
        interval(0, half, right_closed=closed_left),
        interval(half, 1, left_closed=closed_right),
    )
    assert touching == (interval(half, half) if closed_left and closed_right else None)
    count("touching_cases")
# For positive P, F/P+k <= q is equivalent to (k-q)P+F <= 0.
positive = interval(lower=0, left_closed=False)
for fixed, k, target, strict in product(
    [0, 5], [Q(0), Q(1, 100)], [Q(0), Q(1, 200), Q(1, 100), Q(1, 50)], [False, True]
):
    allowed = intersect(
        positive,
        linear_upper(coefficient=k - target, constant=fixed, limit=0, strict=strict),
    )
    for principal in map(Q, [-1, 0, 1, 250, 499, 500, 501, 1000, 1001]):
        ok = principal > 0 and (
            fixed / principal + k < target
            if strict
            else fixed / principal + k <= target
        )
        assert contains(allowed, principal) == ok
        count("fee_limit_cases")
for x in probes + [Q(2) - Q(1, 10**20), Q(5), Q(5) - Q(1, 10**20), Q(5) + Q(1, 10**20)]:
    accepted = contains(interval(upper=2, right_closed=False), x) or contains(
        interval(lower=5, left_closed=False), x
    )
    assert accepted == (x != 5 and (x - 2) / (x - 5) > 0)
    count("strict_ratio_cases")
assert absolute_band(coefficient=1, constant=-5, threshold=0) == interval(5, 5)
assert absolute_band(coefficient=1, constant=-5, threshold=0, strict=True) is None
assert [
    contains(linear_upper(coefficient=-3, constant=5, limit=11, strict=True), x)
    for x in (-3, -2, -1)
] == [False, False, True]
invalid: list[tuple[Callable[[], object], type[Exception]]] = [
    (lambda: contains(None, True), TypeError),
    (lambda: absolute_band(coefficient=False, constant=0, threshold=-1), TypeError),
    (lambda: rational(0.1), TypeError),
    (lambda: rational(True), TypeError),
    (lambda: rational(None), TypeError),
    (lambda: rational("NaN"), ValueError),
    (lambda: rational("1/0"), ZeroDivisionError),
    (lambda: interval(0, 1, left_closed=1), TypeError),
    (lambda: interval(0, 1, right_closed="True"), TypeError),
    (lambda: linear_upper(coefficient=1, constant=0, limit=1, strict=1), TypeError),
    (
        lambda: absolute_band(coefficient=1, constant=0, threshold=1, strict=0),
        TypeError,
    ),
    (lambda: contains(interval(), True), TypeError),
    (lambda: interval(0, 0.1), TypeError),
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
