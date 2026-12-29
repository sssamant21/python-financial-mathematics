"""Reference checks for Section 2.8."""

from fractions import Fraction
import json
from itertools import product, repeat
from collections.abc import Callable
from section_2_08 import (
    q,
    equation,
    scale,
    residual,
    normalized_residual,
    solve_one,
    cash_flow_balance,
)


def run() -> None:
    if not __debug__:
        raise RuntimeError("run without -O: assertions required")
    counts: dict[str, int] = {}

    def count(key: str) -> None:
        counts[key] = counts.get(key, 0) + 1

    row = equation(2, 3, 13)
    assert residual(row, 2, 3) == 0
    for factor in ("1/1000000", "-7", "1000000000"):
        scaled = scale(row, factor)
        for point in ((2, 3), (0, 0), (4, 5)):
            assert residual(scaled, *point) == q(factor) * residual(row, *point)
            assert normalized_residual(scaled, *point) == normalized_residual(
                row, *point
            )
    assert normalized_residual(row, 0, 0) == 1
    assert normalized_residual(equation(0, 0, 0), 3, 5) == 0
    assert solve_one(4, 20) == ("unique", Fraction(5))
    assert solve_one(0, 0) == ("all", None)
    assert solve_one(0, 1) == ("none", None)
    assert cash_flow_balance(12, 100, 50, 1150) == 0
    assert cash_flow_balance(12, 100, 50, 1200) == -50
    for a, b, c, x, y in product([-1, 0, 1], repeat=5):
        source = equation(a, b, c)
        raw = a * x + b * y - c
        size = abs(a * x) + abs(b * y) + abs(c)
        expected = Fraction(abs(raw), size) if size else Fraction(0)
        assert 0 <= expected <= 1 and (expected == 0) == (raw == 0)
        for k in map(q, ["-1e30", "-7/3", "1e-30", 1, "5/2"]):
            changed = scale(iter(source), k)
            assert residual(iter(changed), x, y) == k * raw
            assert normalized_residual(iter(changed), x, y) == expected
            assert scale(changed, 1 / k) == source
            count("scale_cases")
    for price, qty, fee, offset in product(
        [0, 8, 12], [0, 50, 100], [0, 40, 50], [-1, 0, 1]
    ):
        revenue = price * qty - fee + offset
        for k in [Fraction(1, 1000), Fraction(100)]:
            assert (
                cash_flow_balance(k * price, qty, k * fee, k * revenue) == -k * offset
            )
            count("currency_cases")
    assert residual((".1", 0, ".3"), 3, 0) == 0
    assert normalized_residual(("0.1", 0, "0.3"), 3, 0) == 0
    assert scale((5, 0, 10), -7) == equation(-35, 0, -70)
    assert solve_one(-35, -70) == ("unique", Fraction(2))
    assert [x for x in range(-5, 6) if (x - 4) * (x - 2) == 0] == [2, 4]
    assert solve_one(8, 360 + 40) == ("unique", Fraction(50))
    assert cash_flow_balance(8, 50, 40, 360) == 0
    assert residual(scale(row, "1/1000"), 0, 0) == Fraction(-13, 1000)
    assert solve_one(0, -40 + 40) == ("all", None) and solve_one(0, 1) == ("none", None)
    tiny = equation("1e-10", 0, "1e-10")
    assert (
        abs(residual(tiny, 0, 0)) < q("1e-8") and normalized_residual(tiny, 0, 0) == 1
    )
    assert solve_one(tiny[0], tiny[2]) == ("unique", Fraction(1))
    eps = q("1e-10")
    near = equation(1, 1 + eps, 2 + eps)
    assert normalized_residual(near, 2, 0) == eps / (4 + eps)
    bad_rows: list[tuple[object, type[Exception]]] = [
        ((True, 2, 3), TypeError),
        ((1, 0.5, 3), TypeError),
        ((1, 2, None), TypeError),
        ("123", TypeError),
        (b"123", TypeError),
        ({1, 2, 3}, TypeError),
        ({1: 2}, TypeError),
        ((1, 2), ValueError),
        ((1, 2, 3, 4), ValueError),
        ((1, 2, "1/0"), ZeroDivisionError),
    ]
    for bad, error in bad_rows:
        for op in (scale, residual, normalized_residual):
            try:
                if op is scale:
                    scale(bad, 2)
                elif op is residual:
                    residual(bad, 1, 2)
                else:
                    normalized_residual(bad, 1, 2)
            except error:
                pass
            else:
                raise AssertionError("invalid row accepted")
            count("invalid_rows")
    invalid: list[tuple[Callable[[], object], type[Exception]]] = [
        (lambda: scale(row, 0), ValueError),
        (lambda: scale(row, "0"), ValueError),
        (lambda: q(0.5), TypeError),
        (lambda: q(True), TypeError),
        (lambda: scale(repeat(1), 1), ValueError),
        (lambda: residual(row, True, 0), TypeError),
        (lambda: normalized_residual(row, 0, 0.0), TypeError),
        (lambda: cash_flow_balance(1, 1, 0, True), TypeError),
    ]
    for call, exc in invalid:
        try:
            call()
        except exc:
            pass
        else:
            raise AssertionError("invalid input accepted")
        count("rejected_calls")
    print("PASS: " + json.dumps(counts, sort_keys=True))


if __name__ == "__main__":
    run()
