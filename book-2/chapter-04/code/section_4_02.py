"""Section 4.2: approximate continuous growth and logarithms using binary64."""
import math


def finite(value: object, name: str) -> float:
    if type(value) is not int and type(value) is not float:
        raise TypeError(f"{name} must be an int or float (not bool)")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} is too large for finite float conversion") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result


def _nonzero(result: float) -> float:
    """For calculations known to have a nonzero mathematical result."""
    if not math.isfinite(result) or result == 0:
        raise OverflowError("nonzero result outside the usable float range")
    return result


def _scaled(amount: float, rate: float, time: float) -> float:
    if amount < 0 or time < 0:
        raise ValueError("amount and time must be nonnegative")
    if amount == 0 or time == 0 or rate == 0:
        return amount
    exponent = rate * time
    if abs(exponent) <= 700:
        return _nonzero(amount * math.exp(exponent))
    # Avoid forming a huge or tiny standalone factor. The partial products
    # move monotonically between the starting amount and the final result.
    # Beyond +/-1500 even the most extreme binary64 amount cannot compensate.
    if abs(exponent) > 1500:
        raise OverflowError("scaled amount outside the usable float range")
    factor = math.exp(exponent / 4)
    return _nonzero(amount * factor * factor * factor * factor)


def continuous_value(initial: object, rate: object, time: object) -> float:
    return _scaled(finite(initial, "initial"), finite(rate, "rate"), finite(time, "time"))


def continuous_present_value(future: object, rate: object, time: object) -> float:
    return _scaled(finite(future, "future"), -finite(rate, "rate"), finite(time, "time"))


def _log_ratio(end: float, start: float) -> float:
    """Both inputs must already be positive and finite."""
    if min(end, start) >= max(end, start) / 2:
        return math.log1p((end - start) / start)
    return math.log(end) - math.log(start)


def continuous_rate(initial: object, final: object, time: object) -> float:
    start, end, years = finite(initial, "initial"), finite(final, "final"), finite(time, "time")
    if start <= 0 or end <= 0 or years <= 0:
        raise ValueError("initial, final, and time must be positive")
    return 0.0 if start == end else _nonzero(_log_ratio(end, start) / years)


def time_to_target(initial: object, target: object, rate: object) -> float:
    start, end, r = finite(initial, "initial"), finite(target, "target"), finite(rate, "rate")
    if start <= 0 or end <= 0:
        raise ValueError("initial and target must be positive")
    if r == 0:
        if start == end:
            raise ValueError("every nonnegative time reaches the target")
        raise ValueError("target is unreachable at a zero rate")
    if start == end:
        return 0.0
    if (end > start) != (r > 0):
        raise ValueError("target is unreachable in nonnegative time at this rate")
    return _nonzero(_log_ratio(end, start) / r)


def effective_rate(continuous_rate_per_period: object) -> float:
    rate = finite(continuous_rate_per_period, "continuous_rate_per_period")
    result = math.expm1(rate)
    if result <= -1 or not math.isfinite(result):
        raise OverflowError("effective rate cannot be represented in the required domain")
    return result


def continuous_rate_from_effective(effective_rate_per_period: object) -> float:
    rate = finite(effective_rate_per_period, "effective_rate_per_period")
    if rate <= -1:
        raise ValueError("effective rate must exceed -1")
    return math.log1p(rate)


def main() -> None:
    print("Doubling time at 6%:", time_to_target(100, 200, 0.06))
    print("PV of 1000 in 3 years:", continuous_present_value(1000, 0.05, 3))
    print("Continuous rate equivalent to 10% effective:",
          continuous_rate_from_effective(0.10))


if __name__ == "__main__":
    main()
