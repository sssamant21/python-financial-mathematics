"""Section 6.2: finite geometric sums and recurring cash flows."""
import math
from decimal import Context, Decimal, Overflow, localcontext
from fractions import Fraction


def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside finite float range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return value

def periods(value: int) -> int:
    if type(value) is not int:
        raise TypeError("periods must be an integer")
    if value < 0:
        raise ValueError("periods must be nonnegative")
    return value


def _rounded(value: Fraction | Decimal) -> float:
    result = float(value)
    if not math.isfinite(result) or (result == 0 and value != 0):
        raise OverflowError("result outside usable float range")
    return result


def _closed(b: Fraction, q: Fraction, c: Fraction, n: int) -> float:
    """Evaluate q**n * b + c * G_n without rounding either term first."""
    if n == 0 or q == 1:
        return _rounded(b + n*c)
    if q == 0:
        return _rounded(c)
    if q == -1:
        return _rounded(c - b if n % 2 else b)
    delta = q - 1
    change = delta*b + c
    if change == 0:
        return _rounded(b)
    bits = max(q.numerator.bit_length(), q.denominator.bit_length())
    if n * bits <= 100_000:
        return _rounded((change * q**n - c) / delta)

    def dec(x: Fraction) -> Decimal:
        return Decimal(x.numerator) / Decimal(x.denominator)

    # Limit the size of intermediate powers for large horizons.
    with localcontext(Context(prec=1200)):
        try:
            power = dec(abs(q)) ** n
            if q < 0 and n % 2:
                power = -power
            if not power and not c:
                raise OverflowError("balance underflow")
            return _rounded((dec(change) * power - dec(c)) / dec(delta))
        except Overflow as exc:
            raise OverflowError("power exceeds working range") from exc


def geometric_sum(ratio: float, n: int) -> float:
    """Return G_n for any finite real ratio, including zero."""
    return _closed(Fraction(0), Fraction(finite(ratio, "ratio")), Fraction(1), periods(n))


def _factor(rate: float) -> Fraction:
    i = Fraction(finite(rate, "rate"))
    if i <= -1:
        raise ValueError("rate must exceed -1")
    return 1 + i


def rate_geometric_sum(rate: float, n: int) -> float:
    """Form the factor before any rounding of 1 + rate."""
    return _closed(Fraction(0), _factor(rate), Fraction(1), periods(n))


def balance_closed(initial: float, rate: float, cash_flow: float, n: int,
                   timing: str = "end") -> float:
    b = Fraction(finite(initial, "initial"))
    q = _factor(rate)
    c = Fraction(finite(cash_flow, "cash_flow"))
    if timing not in ("end", "begin"):
        raise ValueError("timing must be end or begin")
    return _closed(b, q, c if timing == "end" else q*c, periods(n))


def balance_iterative(initial: float, rate: float, cash_flow: float, n: int,
                      timing: str = "end") -> float:
    """Direct recurrence for checking short schedules."""
    b = Fraction(finite(initial, "initial"))
    q = _factor(rate)
    c = Fraction(finite(cash_flow, "cash_flow"))
    if timing not in ("end", "begin"):
        raise ValueError("timing must be end or begin")
    for _ in range(periods(n)):
        b = b*q + c if timing == "end" else (b+c)*q
    return _rounded(b)


if __name__ == "__main__":
    print("G3 at 1.02:", rate_geometric_sum(0.02, 3))
    print("End contributions:", balance_closed(1000, 0.02, 100, 3))
    print("Begin contributions:", balance_closed(1000, 0.02, 100, 3, "begin"))
