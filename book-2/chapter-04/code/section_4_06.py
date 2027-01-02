"""Section 4.6: multiplicative factors and additive log changes."""
import math

from collections.abc import Iterable, Mapping, Set
from decimal import Context, Decimal, localcontext
from fractions import Fraction

from section_4_02 import finite as finite
import section_4_03 as logs


def _series(values: Iterable[object]) -> tuple[object, ...]:
    if isinstance(values, (str, bytes, bytearray, memoryview, Mapping, Set)):
        raise TypeError("supply an ordered numeric series")
    return tuple(values)


def _return(value: object) -> float:
    r = finite(value, "simple_return")
    if r <= -1:
        raise ValueError("simple return must exceed -1")
    return r


def period_log_return(simple_return: object) -> float:
    return math.log1p(_return(simple_return))


def _unit_product(rates: list[float]) -> bool:
    """Test whether the supplied binary growth factors multiply to one.

    Each exact factor has a power of two as its denominator. An odd
    divisor greater than one in any numerator can never cancel. If all
    numerators are powers of two, only the net exponent matters.
    """
    exponent = 0
    for rate in rates:
        num, den = rate.as_integer_ratio()
        numerator = den + num  # Exact numerator of 1 + rate, always positive.
        if numerator & (numerator - 1):
            return False
        exponent += numerator.bit_length() - den.bit_length()
    return exponent == 0


def cumulative_log_return(simple_returns: Iterable[object]) -> float:
    rates = [_return(r) for r in _series(simple_returns)]
    changes = [math.log1p(r) for r in rates]
    total = math.fsum(changes)
    magnitude = math.fsum(map(abs, changes))
    if magnitude and (total == 0 or abs(total) < 1e-4 * magnitude):
        # fsum cannot recover digits already lost in the individual logs.
        # Recompute the factors from the actual binary64 inputs.
        with localcontext(Context(prec=400)):
            factor = Decimal(1)
            for r in rates:
                factor *= 1 + Decimal.from_float(r)
            total = float(factor.ln())
            # Even 400 digits can round a nonunit product to one.
            if total == 0 and not _unit_product(rates):
                raise OverflowError("log change underflow")
    return total


def cumulative_simple_return(simple_returns: Iterable[object]) -> float:
    return logs.simple_return_from_log(cumulative_log_return(simple_returns))


def price_path_log_return(prices: Iterable[object]) -> float:
    return logs.cumulative_log_return(prices)


def portfolio_simple_return(asset_returns: Iterable[object], weights: Iterable[object]) -> float:
    returns, supplied = _series(asset_returns), _series(weights)
    if not returns or len(returns) != len(supplied):
        raise ValueError("nonempty returns and matching weights required")
    rs = [_return(r) for r in returns]
    ws = [Fraction(finite(w, "weight")) for w in supplied]
    if any(w < 0 for w in ws):
        raise ValueError("long-only weights must be nonnegative")
    mass = sum(ws, Fraction(0))
    if abs(mass - 1) > Fraction(1, 10**12):
        raise ValueError("weights must sum to one")
    # Normalize small rounding discrepancies and round only the final ratio.
    weighted = sum((w * Fraction(r) for w, r in zip(ws, rs)), Fraction(0))
    result = float(weighted / mass)
    if result == 0 and weighted:
        raise OverflowError("portfolio return underflow")
    return result


def portfolio_log_return(asset_returns: Iterable[object], weights: Iterable[object]) -> float:
    return period_log_return(portfolio_simple_return(asset_returns, weights))


if __name__ == "__main__":
    changes = (0.10, -0.05, 0.08)
    print("Cumulative log return:", cumulative_log_return(changes))
    print("Cumulative simple return:", cumulative_simple_return(changes))
    print("Portfolio log return:", portfolio_log_return((0.2, -0.1), (0.5, 0.5)))
