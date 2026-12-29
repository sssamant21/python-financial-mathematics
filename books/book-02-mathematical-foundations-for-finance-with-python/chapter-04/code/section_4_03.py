"""Section 4.3: logarithm rules and positive-price log returns."""
import math
from collections.abc import Iterable, Mapping, Set


def _finite(value: object, name: str) -> float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{name} must be an int or float, excluding bool")
    try:
        x = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} is outside finite float range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x


def finite_positive(value: object, name: str) -> float:
    x = _finite(value, name)
    if x <= 0:
        raise ValueError(f"{name} must be positive")
    return x


def log_product(a: object, b: object) -> float:
    x, y = finite_positive(a, "a"), finite_positive(b, "b")
    # Near one, rounding x*y before taking its log can erase the entire change.
    if 0.5 <= x*y <= 2:
        nx, dx = x.as_integer_ratio()
        ny, dy = y.as_integer_ratio()
        denominator = dx*dy
        return math.log1p((nx*ny - denominator) / denominator)
    return math.log(x) + math.log(y)


def log_quotient(a: object, b: object) -> float:
    x, y = finite_positive(a, "a"), finite_positive(b, "b")
    if min(x, y) >= max(x, y)/2:
        return math.log1p((x-y)/y)
    return math.log(x) - math.log(y)


def log_power(base: object, exponent: object) -> float:
    x = finite_positive(base, "base")
    k = _finite(exponent, "exponent")
    result = k * math.log(x)
    if not math.isfinite(result) or (result == 0 and k != 0 and x != 1):
        raise OverflowError("nonzero log power outside the usable float range")
    return result


def log_return(initial: object, final: object) -> float:
    """Price-only log return for positive, comparable observations."""
    return log_quotient(final, initial)


def cumulative_log_return(prices: Iterable[object]) -> float:
    """Validate every observation and use telescoping to avoid summation drift."""
    if isinstance(prices, (str, bytes, bytearray, memoryview, Mapping, Set)):
        raise TypeError("supply a finite ordered series of prices")
    first = last = 0.0
    count = 0
    for count, value in enumerate(prices, start=1):
        last = finite_positive(value, f"prices[{count-1}]")
        if count == 1:
            first = last
    if count < 2:
        raise ValueError("at least two prices are required")
    return log_return(first, last)


def simple_return_from_log(log_change: object) -> float:
    result = math.expm1(_finite(log_change, "log_change"))
    if result <= -1 or not math.isfinite(result):
        raise OverflowError("simple return cannot be represented above -1 as a finite float")
    return result


if __name__ == "__main__":
    prices = [100, 110, 105]
    value = cumulative_log_return(prices)
    print("Cumulative log return:", value)
    print("Cumulative simple return:", simple_return_from_log(value))
