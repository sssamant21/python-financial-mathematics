"""Independent benchmarks for Book 2 Section 20.1."""

import math
from decimal import Context, Decimal, localcontext
from itertools import product
from section_20_01 import present_value, assess


def near(actual: float, expected: float) -> None:
    assert math.isfinite(actual) and math.isfinite(expected)
    assert abs(actual - expected) <= 1e-10 + 1e-12 * abs(expected), (actual, expected)


def oracle(flow: float, rate: float, years: float) -> float:
    """Evaluate exp(x/4096) by Taylor series, then square twelve times."""
    with localcontext(Context(prec=120)):
        x = -Decimal(rate) * Decimal(years) / 4096
        assert abs(x) <= Decimal("0.25")
        term = total = Decimal(1)
        for n in range(1, 81):
            term *= x / n
            total += term
        for _ in range(12):
            total *= total
        return float(Decimal(flow) * total)


def rejects(exc: type[Exception], *args: object) -> None:
    try:
        present_value(*args)
    except exc:
        return
    raise AssertionError(f"expected {exc.__name__}")


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert present_value(1000, 0, 5) == present_value(1000, 0.05, 0) == 1000
    assert present_value(0, -1e308, 1e308) == 0
    near(present_value(1000, 0.05, 2), 904.8374180359596)
    monthly = math.expm1(0.05 / 12)
    near(present_value(1000, 0.05, 2), 1000 / (1 + monthly) ** 24)
    near(
        present_value(400 + 600, 0.05, 2),
        present_value(400, 0.05, 2) + present_value(600, 0.05, 2),
    )
    assert present_value(1000, 0.04, 2) < present_value(1000, 0.03, 2)
    assert present_value(-1000, 0.04, 2) > present_value(-1000, 0.03, 2)
    count = 0
    for f, r, t in product(
        (-1e300, -1000.0, -1e-300, 1e-300, 1000.0, 1e300),
        (-400.0, -0.02, 0.0, 1e-16, 0.05, 400.0),
        (0.0, 0.25, 1.0, 2.0),
    ):
        ref = oracle(f, r, t)
        if not math.isfinite(ref) or ref == 0:
            rejects(ValueError, f, r, t)
        else:
            actual = present_value(f, r, t)
            near(actual, ref)
            assert actual != 0 and abs(actual - ref) <= math.ulp(ref)
        count += 1
    for i in range(3):
        for bad in (True, "1", None, math.nan, math.inf, -math.inf, 10**400):
            args: list[object] = [1000, 0.05, 2]
            args[i] = bad
            rejects(ValueError if type(bad) in (int, float) else TypeError, *args)
    rejects(ValueError, 1000, 0.05, -1)
    rejects(ValueError, 0, 0.05, -1)
    rejects(ValueError, 1000, -1000, 2)
    rejects(ValueError, 1, 1000, 2)
    report = assess()
    assert report["runtime_certified"] is False
    assert report["independent_review_completed"] is False
    assert report["negative_rate"] == oracle(1000, -0.02, 2)
    print(f"PASS Section 20.1 including {count} series benchmarks")


if __name__ == "__main__":
    run()
