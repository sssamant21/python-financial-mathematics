"""Independent exact row reduction, original residuals, domains, and invariance."""

from fractions import Fraction as Q
from itertools import product
import json
from collections.abc import Callable, Iterable
from itertools import repeat
from section_2_07 import rational, row, solve_system, residuals, allocation

if not __debug__:
    raise RuntimeError("run without -O: assertions required")
counts: dict[str, int] = {}


def count(name: str) -> None:
    counts[name] = counts.get(name, 0) + 1


def reduce_reference(
    first: Iterable[int], second: Iterable[int]
) -> tuple[str, tuple[Q, Q] | None]:
    # Normalize pivots and clear their columns; no determinant formulas.
    rows = [list(map(Q, first)), list(map(Q, second))]
    pivot_row = 0
    pivots = []
    for column in range(2):
        candidate = next((i for i in range(pivot_row, 2) if rows[i][column]), None)
        if candidate is None:
            continue
        rows[pivot_row], rows[candidate] = rows[candidate], rows[pivot_row]
        factor = rows[pivot_row][column]
        rows[pivot_row] = [v / factor for v in rows[pivot_row]]
        for i in range(2):
            if i != pivot_row:
                factor = rows[i][column]
                rows[i] = [v - factor * w for v, w in zip(rows[i], rows[pivot_row])]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == 2:
            break
    if any(a == b == 0 and c != 0 for a, b, c in rows):
        return "none", None
    if len(pivots) == 2:
        return "unique", (rows[0][2], rows[1][2])
    return ("line" if pivots else "all_pairs"), None


for six in product([-1, 0, 1], repeat=6):
    first: tuple[int, ...] = six[:3]
    second: tuple[int, ...] = six[3:]
    got = solve_system(first, second)
    kind, point = reduce_reference(first, second)
    assert got["kind"] == kind, (six, got, kind)
    if kind == "unique":
        assert got["point"] == point
        assert residuals(first, second, point) == (Q(0), Q(0))
    elif kind == "line":
        base, direction = got["base"], got["direction"]
        assert direction != (Q(0), Q(0))
        for t in [Q(-3), Q(-1, 2), Q(0), Q(2, 3), Q(5)]:
            point = (base[0] + t * direction[0], base[1] + t * direction[1])
            assert residuals(first, second, point) == (Q(0), Q(0))
            count("line_membership_cases")
    elif kind == "all_pairs":
        assert residuals(first, second, (Q(7, 3), -11)) == (Q(0), Q(0))
    # Equation order and nonzero scaling preserve classification.
    swapped = solve_system(second, first)
    scaled = solve_system(tuple(-3 * v for v in first), tuple(2 * v for v in second))
    assert swapped["kind"] == scaled["kind"] == kind
    if kind == "unique":
        assert swapped["point"] == scaled["point"] == got["point"]
    count("grid_systems")
    count("swap_and_scale_cases")

for a, b, d, e in product(range(-2, 3), repeat=4):
    if a * e == d * b:
        continue
    for x, y in [(Q(-3, 2), Q(7, 3)), (Q(0), Q(0)), (Q(12), Q(-9))]:
        one = (a, b, a * x + b * y)
        two = (d, e, d * x + e * y)
        assert solve_system(one, two)["point"] == (x, y)
        count("planted_unique_pairs")

for r1, r2 in product([Q(-1, 10), Q(0), Q(1, 25), Q(3, 50)], repeat=2):
    for budget in [0, 10, 1000]:
        low = min(r1, r2) * budget
        high = max(r1, r2) * budget
        for target in [low - 1, low, (low + high) / 2, high, high + 1]:
            report = allocation(
                budget=budget, rate_one=r1, rate_two=r2, interest=target
            )
            assert (report["feasible"] != "empty") == (low <= target <= high)
            if report["algebraic"]["kind"] == "unique":
                assert report["residuals"] == (Q(0), Q(0))
                x, y = report["algebraic"]["point"]
                assert x + y == budget and r1 * x + r2 * y == target
                assert (report["feasible"] == "unique") == (x >= 0 and y >= 0)
            elif report["feasible"] == "segment":
                assert report["x_interval"] == (Q(0), Q(budget))
                for x in [Q(0), Q(budget, 2), Q(budget)]:
                    assert r1 * x + r2 * (budget - x) == target
            elif report["feasible"] == "unique":
                assert report["point"] == (Q(0), Q(0))
            if report["feasible"] == "unique":
                assert min(report["point"]) >= 0 and report["residuals"] == (Q(0), Q(0))
            else:
                assert "point" not in report
            count("allocation_boundary_cases")

assert solve_system((1, 1, 18), (3, -1, 10))["point"] == (Q(7), Q(11))
assert solve_system((20, 50, 700), (2, 1, 34))["point"] == (Q(25, 2), Q(9))
assert solve_system((3, -6, 9), (1, -2, 3))["kind"] == "line"
assert solve_system((3, -6, 9), (1, -2, 4))["kind"] == "none"
assert solve_system((0, 0, 0), (0, 0, 0))["kind"] == "all_pairs"
assert solve_system((0, 0, 2), (1, 1, 1))["kind"] == "none"
assert allocation(budget=2000, rate_one=".03", rate_two=".07", interest=100)[
    "algebraic"
]["point"] == (Q(1000), Q(1000))
assert allocation(budget=2000, rate_one=".03", rate_two=".07", interest=150)[
    "algebraic"
]["point"] == (Q(-250), Q(2250))
assert (
    allocation(budget=500, rate_one=".04", rate_two=".04", interest=21)["feasible"]
    == "empty"
)
for t in [Q(-3), Q(0), Q(1, 2), Q(4)]:
    assert residuals((3, -6, 9), (1, -2, 3), (3 + 2 * t, t)) == (Q(0), Q(0))
assert residuals((0, 2, 8), (0, 0, 0), (3, 5)) == (Q(2), Q(0))
assert solve_system((0, 2, 8), (3, 0, 9))["point"] == (Q(3), Q(4))
assert rational(".04") == Q(1, 25)
assert solve_system(iter([1, 1, "10"]), iter([2, -1, 2]))["point"] == (Q(4), Q(6))
assert residuals((1, 1, 10), (2, -1, 2), iter([4, 6])) == (Q(0), Q(0))
assert residuals((1, 1, 10), (2, -1, 2), (4, 7)) == (Q(1), Q(-1))
for gap in (Q(1, 100), Q(1, 10**30)):
    for sign in [-1, 1]:
        second_rate = Q(1, 20) + sign * gap
        exact = allocation(
            budget=1000,
            rate_one=Q(1, 20),
            rate_two=second_rate,
            interest=50 + sign * gap * 600,
        )
        assert exact["point"] == (Q(400), Q(600))
        count("rate_gap_cases")
assert residuals((0, 0, 0), (0, -6, -24), (3, 5)) == (Q(0), Q(-6))
assert solve_system((2, 3, 19), (4, -1, 17))["point"] == (Q(5), Q(3))
invalid: list[tuple[Callable[[], object], type[Exception]]] = [
    (lambda: row("123"), TypeError),
    (lambda: row(b"123"), TypeError),
    (lambda: row({1, 2, 3}), TypeError),
    (lambda: row({1: 2, 2: 3, 3: 4}), TypeError),
    (lambda: row(repeat(1)), ValueError),
    (lambda: residuals((1, 0, 1), (0, 1, 2), "12"), TypeError),
    (lambda: rational(True), TypeError),
    (lambda: rational(0.04), TypeError),
    (lambda: rational(None), TypeError),
    (lambda: rational("NaN"), ValueError),
    (lambda: rational("1/0"), ZeroDivisionError),
    (lambda: row([1, 2]), ValueError),
    (lambda: row([1, 2, 3, 4]), ValueError),
    (lambda: row([1, False, 3]), TypeError),
    (lambda: residuals((1, 1, 2), (1, -1, 0), (1,)), ValueError),
    (lambda: allocation(budget=-1, rate_one=0, rate_two=1, interest=0), ValueError),
    (
        lambda: allocation(budget=1, rate_one=0.04, rate_two=".06", interest=0),
        TypeError,
    ),
]
for operation, error in invalid:
    try:
        operation()
    except error:
        pass
    else:
        raise AssertionError("expected " + error.__name__)
    count("rejected_calls")
print("PASS: " + json.dumps(counts, sort_keys=True))
