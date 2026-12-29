from collections.abc import Iterable, Mapping
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from math import fsum, isclose, isfinite

Payment = tuple[int, int | float]


def finite_amount(value: object, name: str) -> int | float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{name} must be a built-in int or float, excluding bool")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} exceeds supported range") from exc
    if not isfinite(result):
        raise ValueError(f"{name} must be finite")
    return value


def dated_payments(
    *, periods: Iterable[object], amounts: Iterable[object]
) -> tuple[Payment, ...]:
    """Finite iterables; nonnegative integer dates; signed, single-currency amounts."""
    records = []
    for period, amount in zip(periods, amounts, strict=True):
        if type(period) is not int:
            raise TypeError("period labels must be built-in integers, excluding bool")
        if period < 0:
            raise ValueError("period labels must be nonnegative")
        records.append((period, finite_amount(amount, "amount")))
    return tuple(records)


def periodic_payments(
    amounts: Iterable[object], *, first_period: object = 1
) -> tuple[Payment, ...]:
    """Consecutive whole periods; preserve amount order and repeated amounts."""
    if type(first_period) is not int:
        raise TypeError("first_period must be a built-in integer, excluding bool")
    if first_period < 0:
        raise ValueError("first_period must be nonnegative")
    records = tuple(enumerate(amounts, start=first_period))
    return dated_payments(
        periods=(t for t, _ in records), amounts=(c for _, c in records)
    )


def present_value(
    *, periods: Iterable[object], amounts: Iterable[object], period_rate: object
) -> float:
    """Constant effective period rate; empty schedule has value zero."""
    rate = finite_amount(period_rate, "period_rate")
    if rate <= -1:
        raise ValueError("period_rate must be greater than -1")
    records = dated_payments(periods=periods, amounts=amounts)
    total = Fraction(0)
    growth = 1 + Fraction(rate)
    bits = max(growth.numerator.bit_length(), growth.denominator.bit_length())
    for t, cash in records:
        if cash == 0:
            continue
        if rate == 0 or t == 0:
            term = Fraction(cash)
        elif t * bits <= 65536:
            term = Fraction(cash) / growth**t
        else:
            # Avoid enormous integer powers for long horizons.
            with localcontext(Context(prec=800)):
                factor = (Decimal(1) + Decimal(rate)) ** t
                discounted = Decimal(cash) / factor
                if not isfinite(float(discounted)) or float(discounted) == 0:
                    raise ArithmeticError("discounted payment outside supported range")
                term = Fraction(discounted)
        if not isfinite(float(term)) or float(term) == 0:
            raise ArithmeticError("nonzero payment outside supported range")
        total += term
    result = float(total)
    if not isfinite(result) or (total and result == 0):
        raise ArithmeticError("schedule total outside supported range")
    return result


def portfolio_value(
    holdings: Mapping[str, float], prices: Mapping[str, float]
) -> float:
    """Match the example's finite, same-currency prices by instrument label."""
    if holdings.keys() != prices.keys():
        raise ValueError("instrument labels do not match")
    return fsum(holdings[label] * prices[label] for label in holdings)


def main() -> None:
    records = periodic_payments([100, 120], first_period=1)
    for position, (time, amount) in enumerate(records):
        print(f"Position {position} -> period {time}: {amount:.2f}")
    end_value = present_value(periods=[1, 2], amounts=[100, 120], period_rate=0.1)
    early_value = present_value(periods=[0, 1], amounts=[100, 120], period_rate=0.1)
    assert isclose(early_value, 1.1 * end_value, rel_tol=1e-12)
    print(f"End-period PV: {end_value:.6f}")
    print(f"One-period-earlier PV: {early_value:.6f}")
    repeated = dated_payments(periods=[1, 1, 2], amounts=[100, -5, 120])
    assert len(repeated) == 3
    print(f"Repeated-date records retained: {len(repeated)}")
    holdings, prices = {"A": 2, "B": 3}, {"B": 20, "A": 10}
    labelled_value = portfolio_value(holdings, prices)
    assert labelled_value == 80
    print(f"Value matched by instrument label: {labelled_value:.2f}")


if __name__ == "__main__":
    main()
