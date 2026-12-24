"""Classical implication and explicit finite input-check schemas."""

import math
from collections.abc import Iterable
from typing import TypedDict, TypeGuard


class Review(TypedDict):
    passed: bool
    failed: tuple[str, ...]


class GrowthReview(Review):
    conditions: dict[str, bool]


def implies(p: object, q: object) -> bool:
    if type(p) is not bool or type(q) is not bool:
        raise TypeError("implication requires two Boolean values")
    return (not p) or q


def supported_finite(value: object) -> TypeGuard[int | float]:
    if type(value) is not int and type(value) is not float:
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def review_checks(checks: object, *, required: object) -> Review:
    if (type(required) is not tuple and type(required) is not list) or not required:
        raise ValueError("declare a nonempty list or tuple of required names")
    if any(type(name) is not str or not name for name in required):
        raise ValueError("required names must be nonempty strings")
    if len(set(required)) != len(required):
        raise ValueError("required names must be unique")
    if type(checks) is not dict:
        raise TypeError("checks must be a dictionary")
    if any(type(name) is not str for name in checks):
        raise ValueError("observed names must be built-in strings")
    if set(checks) != set(required):
        raise ValueError("check names must exactly match the schema")
    if any(type(checks[name]) is not bool for name in required):
        raise TypeError("check results must be Boolean values")
    return {
        "passed": all(checks[name] for name in required),
        "failed": tuple(name for name in required if not checks[name]),
    }


def review_pairs(pairs: Iterable[tuple[object, object]], *, required: object) -> Review:
    """Check each incoming name before a later result can overwrite it."""
    checks: dict[str, object] = {}
    for name, result in pairs:
        if type(name) is not str or not name:
            raise ValueError("observed names must be nonempty strings")
        if name in checks:
            raise ValueError(f"duplicate check: {name}")
        checks[name] = result
    return review_checks(checks, required=required)


def growth_inputs_report(
    *, principal: object, period_rate: object, periods: object
) -> GrowthReview:
    conditions = {
        "principal_domain": supported_finite(principal) and principal >= 0,
        "rate_domain": supported_finite(period_rate) and period_rate > -1,
        "period_domain": type(periods) is int and periods >= 0,
    }
    report = review_checks(
        conditions,
        required=("principal_domain", "rate_domain", "period_domain"),
    )
    return {"conditions": conditions, **report}


def main() -> None:
    for p, q in [(True, True), (True, False), (False, True), (False, False)]:
        print(f"{p} -> {q}: {implies(p, q)}")
    valid = growth_inputs_report(principal=1000, period_rate=0.04, periods=3)
    invalid = growth_inputs_report(principal=1000, period_rate=-1, periods=3)
    print(f"Valid inputs: {valid['passed']}")
    print(f"Invalid inputs accepted: {invalid['passed']}")
    print(f"Failed conditions: {invalid['failed']}")
    print(f"all([]): {all([])}")


if __name__ == "__main__":
    main()
