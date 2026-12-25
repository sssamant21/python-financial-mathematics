"""Section 5.4: closed forms for first-order balance recurrences."""
import math
from collections.abc import Iterable
from decimal import Context, Decimal, Overflow, localcontext
from fractions import Fraction


def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be int or float, excluding bool")
    try:
        number = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} exceeds finite float range") from exc
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite")
    return number

def periods_value(value: int) -> int:
    if type(value) is not int:
        raise TypeError("periods must be an integer")
    if value < 0:
        raise ValueError("periods must be nonnegative")
    return value


def _rounded(amount: Fraction | Decimal) -> float:
    result = float(amount)
    if not math.isfinite(result) or (result == 0 and amount != 0):
        raise OverflowError("result outside usable float range")
    return result


def annuity_factor(rate: float, periods: int) -> float:
    """Accumulate one unit at the end of each period."""
    return closed_balance(0, rate, 1, periods)


def closed_balance(initial: float, rate: float, payment: float, periods: int,
                   timing: str = "end") -> float:
    b = Fraction(finite(initial, "initial"))
    i = Fraction(finite(rate, "rate"))
    c = Fraction(finite(payment, "payment"))
    n = periods_value(periods)
    if i <= -1:
        raise ValueError("periodic factor must be positive")
    if timing not in ("end", "begin"):
        raise ValueError("timing must be 'end' or 'begin'")
    if n == 0 or i == 0:
        return _rounded(b + n * c)

    q = 1 + i
    if timing == "begin":
        c *= q
    # Combine the coefficients before exponentiation to preserve fixed points.
    change = i * b + c
    if not change:
        return float(b)
    bits = max(q.numerator.bit_length(), q.denominator.bit_length())
    if n * bits <= 100_000:
        return _rounded((change * q**n - c) / i)

    # Bound the size of the power for long schedules. Preserve the input rate.
    def decimal(x: Fraction) -> Decimal:
        return Decimal(x.numerator) / Decimal(x.denominator)

    with localcontext(Context(prec=1200)):
        try:
            power = decimal(q) ** n
            if not power and not c:
                raise OverflowError("balance underflow")
            return _rounded((decimal(change) * power - decimal(c)) / decimal(i))
        except Overflow as exc:
            raise OverflowError("balance exceeds working range") from exc


def iterative_balance(initial: float, rates: Iterable[float], payments: Iterable[float],
                      timing: str = "end") -> float:
    b = finite(initial, "initial")
    rate_values = tuple(finite(x, "rate") for x in rates)
    cash_flows = tuple(finite(x, "payment") for x in payments)
    if len(rate_values) != len(cash_flows):
        raise ValueError("rates and payments must have equal lengths")
    if timing not in ("end", "begin"):
        raise ValueError("timing must be 'end' or 'begin'")
    for i, c in zip(rate_values, cash_flows):
        if i <= -1:
            raise ValueError("periodic factor must be positive")
        b = (1+i)*b+c if timing == "end" else (b+c)*(1+i)
        if not math.isfinite(b):
            raise OverflowError("balance exceeds finite float range")
    return b

def variable_closed_balance(initial: float, rates: Iterable[float],
                            payments: Iterable[float]) -> float:
    """Independent product/sum representation for end-of-period cash flows."""
    b = finite(initial, "initial")
    rate_values = tuple(finite(x, "rate") for x in rates)
    cash_flows = tuple(finite(x, "payment") for x in payments)
    if len(rate_values) != len(cash_flows):
        raise ValueError("rates and payments must have equal lengths")
    if any(i <= -1 for i in rate_values):
        raise ValueError("periodic factor must be positive")
    # At step k, weight includes only factors strictly after payment k.
    weight = Fraction(1)
    total = Fraction(0)
    for rate, payment in zip(reversed(rate_values), reversed(cash_flows)):
        total += Fraction(payment) * weight
        weight *= 1 + Fraction(rate)
    return _rounded(Fraction(b) * weight + total)


if __name__ == "__main__":
    print("End-of-period closed form:", closed_balance(1000, 0.02, 100, 3))
    print("Beginning-of-period closed form:",
          closed_balance(1000, 0.02, 100, 3, timing="begin"))
    print("Iterative baseline:",
          iterative_balance(1000, (0.02,)*3, (100,)*3))
