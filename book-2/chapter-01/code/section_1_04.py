from fractions import Fraction
from math import isfinite


def finite_float(value: object) -> float | None:
    """Return a supported finite float, or None for an excluded input."""
    if type(value) is not int and type(value) is not float:
        return None
    try:
        result = float(value)
    except OverflowError:
        return None
    return result if isfinite(result) else None


def finite_number(value: object) -> int | float | None:
    """Check the supported range while preserving exact integer comparisons."""
    if type(value) is int or type(value) is float:
        if finite_float(value) is not None:
            return value
    return None


def interval_contains(
    value: object,
    lower: object,
    upper: object,
    *,
    left_closed: bool = True,
    right_closed: bool = True,
) -> bool:
    """Finite bounds only; invalid configuration raises; excluded value returns False."""
    lo, hi = finite_number(lower), finite_number(upper)
    if lo is None or hi is None or lo > hi:
        raise ValueError("finite bounds with lower <= upper required")
    if type(left_closed) is not bool or type(right_closed) is not bool:
        raise TypeError("endpoint flags must be bool")
    x = finite_number(value)
    if x is None:
        return False
    left = x >= lo if left_closed else x > lo
    right = x <= hi if right_closed else x < hi
    return left and right


def effective_rate_member(value: object) -> bool:
    """Finite real representation and strictly positive growth factor."""
    rate = finite_float(value)
    return rate is not None and rate > -1


# Keep the original import available to earlier readers.
discount_rate_member = effective_rate_member


def growth_domain_member(principal: object, rate: object, periods: object) -> bool:
    amount = finite_float(principal)
    return (
        amount is not None
        and amount >= 0
        and effective_rate_member(rate)
        and type(periods) is int
        and periods >= 0
    )


def long_only_pair_member(
    first: object, second: object, *, budget_tol: float = 1e-12
) -> bool:
    """Exact represented [0,1] bounds; approximate absolute budget check only."""
    tol = finite_number(budget_tol)
    if tol is None or tol < 0:
        raise ValueError("budget_tol must be finite and nonnegative")
    a, b = finite_number(first), finite_number(second)
    if a is None or b is None or not (0 <= a <= 1 and 0 <= b <= 1):
        return False
    residual = Fraction(a) + Fraction(b) - 1
    return abs(residual) <= Fraction(tol)


def main() -> None:
    first = {"USD", "EUR"}
    second = {"EUR", "JPY"}
    print(f"Intersection: {sorted(first & second)}")
    print(f"Union: {sorted(first | second)}")
    for rate in (-1.0, -0.05, 0.0):
        print(f"Effective interest rate {rate}: {effective_rate_member(rate)}")
    print(f"[0,1] contains 0: {interval_contains(0, 0, 1)}")
    print(
        f"(0,1) contains 0: {interval_contains(0, 0, 1, left_closed=False, right_closed=False)}"
    )
    print(f"Growth triple (1000,0.05,2): {growth_domain_member(1000, 0.05, 2)}")
    print(f"Weights (0.4,0.6): {long_only_pair_member(0.4, 0.6)}")
    print(f"Weights (0.8,0.8): {long_only_pair_member(0.8, 0.8)}")
    assert interval_contains(1, 1, 1)
    assert not interval_contains(1, 1, 1, left_closed=False)
    assert not long_only_pair_member(-1e-15, 1.0)


if __name__ == "__main__":
    main()
