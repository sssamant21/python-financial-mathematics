"""Section 7.4: limits at infinity, asymptotes and steady states."""
import math

from decimal import Context, Decimal, Overflow, localcontext
from fractions import Fraction
from section_7_02 import finite as finite


def _number(value: float, name: str) -> Fraction:
    """Interpret the displayed decimal spelling of a validated model input."""
    finite(value, name)
    return Fraction(str(value))


def _count(n: int) -> None:
    if type(n) is not int:
        raise TypeError("periods must be an integer")
    if n < 0:
        raise ValueError("periods must be nonnegative")


def _rounded(value: Fraction | Decimal) -> float:
    result = float(value)
    if not math.isfinite(result) or (not result and value):
        raise OverflowError("nonzero result outside usable float range")
    return result


def _scaled(base: Fraction, q: Fraction, n: int, offset: Fraction) -> float:
    """Compute offset + base*q**n without rounding the two parts first."""
    if not base or (not q and n):
        return _rounded(offset)
    if n * max(q.numerator.bit_length(), q.denominator.bit_length()) <= 100_000:
        return _rounded(offset + base * q**n)

    def dec(x: Fraction) -> Decimal:
        return Decimal(x.numerator) / Decimal(x.denominator)

    with localcontext(Context(prec=1200)):
        try:
            term = dec(base) * dec(q)**n
            if not term and not offset:
                raise OverflowError("power below working range")
            return _rounded(dec(offset) + term)
        except Overflow as exc:
            raise OverflowError("power exceeds working range") from exc


def rational(x: float) -> float:
    x = finite(x, "x")
    if abs(x) >= 1:
        y = 1/x
        return (4+3*y+y*y)/(2+7*y*y)
    return (4*x*x+3*x+1)/(2*x*x+7)

def reciprocal(x: float) -> float:
    x = finite(x, "x")
    if x == 2:
        raise ValueError("vertical asymptote")
    return 1/(x-2)


def _inputs(initial: float, contribution: float, multiplier: float,
            periods: int) -> tuple[Fraction, Fraction, Fraction]:
    _count(periods)
    q = _number(multiplier, "multiplier")
    if q < 0:
        raise ValueError("multiplier must be nonnegative")
    return _number(initial, "initial"), _number(contribution, "contribution"), q


def steady_state(initial: float, contribution: float, multiplier: float) -> float:
    """Return the limit attracting every initial balance."""
    _, c, q = _inputs(initial, contribution, multiplier, 0)
    if q >= 1:
        raise ValueError("requires 0 <= multiplier < 1")
    return _rounded(c/(1-q))


def balance(initial: float, contribution: float, multiplier: float, periods: int) -> float:
    b, c, q = _inputs(initial, contribution, multiplier, periods)
    if not periods or q == 1:
        return _rounded(b + periods*c)
    fixed = c/(1-q)
    return _scaled(b-fixed, q, periods, fixed)


def iterative_balance(initial: float, contribution: float, multiplier: float, periods: int) -> float:
    """Exact step-by-step reference for short schedules."""
    b, c, q = _inputs(initial, contribution, multiplier, periods)
    for _ in range(periods):
        b = q*b+c
    return _rounded(b)


def perpetuity(first_payment: float, growth: float, rate: float) -> float:
    return tail(first_payment, growth, rate, 0)


def tail(first_payment: float, growth: float, rate: float, periods: int) -> float:
    _count(periods)
    c = _number(first_payment, "first_payment")
    g = _number(growth, "growth")
    r = _number(rate, "rate")
    if g <= -1 or r <= -1:
        raise ValueError("rates must exceed -1")
    if not c:
        return 0.0
    if r <= g:
        raise ValueError("nonzero perpetuity requires rate > growth")
    return _scaled(c/(r-g), (1+g)/(1+r), periods, Fraction(0))


if __name__ == "__main__":
    for x in (10, 100, 1000, 1e10, -1e10):
        print(f"x={x:.6g}, rational={rational(x):.12f}")
    for n in (0, 1, 5, 10, 50, 200):
        print(f"n={n}, balance={balance(100, 50, 0.9, n):.8f}")
    print("steady state:", steady_state(100, 50, 0.9))
    print("perpetuity:", perpetuity(100, 0.02, 0.06))
    print("unstable fixed point:", balance(-1000, 50, 1.05, 1000))
    print("tail after ten payments:", tail(100, 0.02, 0.06, 10))
