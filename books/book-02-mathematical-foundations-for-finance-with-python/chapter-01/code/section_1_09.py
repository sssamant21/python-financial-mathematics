"""Exact affine-fee comparisons and finite counterexample searches."""

from collections.abc import Iterable, Mapping, Set
from fractions import Fraction
from typing import TypedDict
from itertools import combinations


class SearchReport(TypedDict):
    claim: str
    amounts: tuple[Fraction, ...]
    fixed_fee: Fraction
    fee_rate: Fraction
    pairs_checked: int
    counterexample: dict[str, Fraction] | None
    scope: str


def rational(value: object) -> Fraction:
    if (
        type(value) is not int
        and type(value) is not str
        and type(value) is not Fraction
    ):
        raise TypeError("use an integer, rational string, or Fraction")
    return Fraction(value)


def fee_metrics(
    *, amount: object, fixed_fee: object, fee_rate: object
) -> dict[str, Fraction]:
    x, fixed, rate = map(rational, (amount, fixed_fee, fee_rate))
    if x <= 0 or fixed < 0 or rate < 0:
        raise ValueError("require amount > 0 and nonnegative fee parameters")
    total = fixed + rate * x
    return {"total": total, "effective": total / x}


def search_pairs(
    *, amounts: Iterable[object], fixed_fee: object, fee_rate: object, claim: str
) -> SearchReport:
    """Check every pair in a small ordered input and keep the first failure."""
    if isinstance(amounts, (str, bytes, bytearray, memoryview, Mapping, Set)):
        raise TypeError("provide an ordered collection or iterator of amounts")
    claims = ("effective_nonincreasing", "effective_strictly_decreasing")
    if type(claim) is not str or claim not in claims:
        raise ValueError("unknown claim")
    xs = tuple(rational(x) for x in amounts)
    if len(xs) < 2 or any(x <= 0 for x in xs):
        raise ValueError("provide at least two positive amounts")
    if any(a >= b for a, b in zip(xs, xs[1:])):
        raise ValueError("amounts must be strictly increasing")
    fixed, rate = rational(fixed_fee), rational(fee_rate)
    metrics = [fee_metrics(amount=x, fixed_fee=fixed, fee_rate=rate) for x in xs]
    checked = 0
    witness = None
    for i, j in combinations(range(len(xs)), 2):
        left, right = metrics[i]["effective"], metrics[j]["effective"]
        holds = right <= left if claim == claims[0] else right < left
        checked += 1
        if not holds and witness is None:
            witness = {
                "a": xs[i],
                "b": xs[j],
                "effective_a": left,
                "effective_b": right,
            }
    return {
        "claim": claim,
        "amounts": xs,
        "fixed_fee": fixed,
        "fee_rate": rate,
        "pairs_checked": checked,
        "counterexample": witness,
        "scope": "supplied finite candidate pairs only",
    }


def main() -> None:
    for x in (100, 200):
        m = fee_metrics(amount=x, fixed_fee=5, fee_rate="0.01")
        print(f"Amount {x}: total={m['total']}, effective={m['effective']}")
    strict = search_pairs(
        amounts=(100, 200, 400),
        fixed_fee=0,
        fee_rate="0.01",
        claim="effective_strictly_decreasing",
    )
    weak = search_pairs(
        amounts=(100, 200, 400),
        fixed_fee=0,
        fee_rate="0.01",
        claim="effective_nonincreasing",
    )
    print(f"Strict claim witness: {strict['counterexample']}")
    print(f"Non-strict claim witness: {weak['counterexample']}")
    print(f"Pairs checked per search: {weak['pairs_checked']}")
    print(f"Scope: {weak['scope']}")


if __name__ == "__main__":
    main()
