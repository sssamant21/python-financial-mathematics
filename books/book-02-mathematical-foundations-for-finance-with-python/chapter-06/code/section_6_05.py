"""Section 6.5: finite growing payment streams and growing perpetuities."""
import math
from decimal import Context, Decimal, Overflow, localcontext
from fractions import Fraction

from section_6_02 import finite as finite, periods as periods


def _rounded(value: Decimal | Fraction) -> float:
    result = float(value)
    if not math.isfinite(result) or (result == 0 and value != 0):
        raise OverflowError("result outside usable float range")
    return result


def _inputs(first_payment: float, growth: float, rate: float, timing: str,
            kind: str = "pv") -> tuple[float, float, float]:
    c = finite(first_payment, "first_payment")
    g = finite(growth, "growth")
    r = finite(rate, "rate")
    if g <= -1 or r <= -1:
        raise ValueError("rates must exceed -1")
    if kind not in ("pv", "fv") or timing not in ("end", "begin"):
        raise ValueError("invalid valuation convention")
    return c, g, r


def geometric_factor(log_ratio: float, n: int) -> float:
    """Near-equality demonstration for a supplied logarithm."""
    x = finite(log_ratio, "log_ratio")
    periods(n)
    if n <= 1 or x == 0:
        return float(n)
    if x > 0:
        # Reverse the powers to avoid an unnecessary exp(n*x) overflow.
        return math.exp((n-1)*x) * math.expm1(-n*x) / math.expm1(-x)
    return math.expm1(n*x) / math.expm1(x)


def growing_value(first_payment: float, growth: float, rate: float, n: int,
                  kind: str = "pv", timing: str = "end") -> float:
    """Evaluate only the requested valuation date."""
    inputs = _inputs(first_payment, growth, rate, timing, kind)
    periods(n)
    with localcontext(Context(prec=450)):
        c, g, r = map(Decimal, inputs)
        if not n or not c:
            return 0.0
        d, h = 1 + r, 1 + g
        try:
            if kind == "pv":
                value = c*n/d if r == g else c*(1 - (h/d)**n)/(r-g)
            elif r == g:
                value = c*n*d**(n-1)
            else:
                value = c*(d**n - h**n)/(r-g)
            if timing == "begin":
                value *= d
            if not value:
                raise OverflowError("nonzero stream below working range")
            return _rounded(value)
        except Overflow as exc:
            raise OverflowError("valuation exceeds working range") from exc


def direct_value(first_payment: float, growth: float, rate: float, n: int,
                 kind: str = "pv", timing: str = "end") -> float:
    """Sum dated cash flows using fractions for short verification schedules."""
    c, g, r = map(Fraction, _inputs(first_payment, growth, rate, timing, kind))
    periods(n)
    horizon = 0 if kind == "pv" else n
    first_date = 1 if timing == "end" else 0
    total = Fraction(0)
    for k in range(n):
        total += c * (1 + g)**k * (1 + r)**(horizon - first_date - k)
    return _rounded(total)


def growing_perpetuity(first_payment: float, growth: float, rate: float,
                       timing: str = "end") -> float:
    c, g, r = map(Fraction, _inputs(first_payment, growth, rate, timing))
    if not c:
        return 0.0
    if r <= g:
        raise ValueError("nonzero perpetuity requires rate > growth")
    return _rounded(c * (1 + r if timing == "begin" else 1) / (r - g))


if __name__ == "__main__":
    for timing in ("end", "begin"):
        print(timing, "PV:", growing_value(100, 0.03, 0.05, 3, "pv", timing))
        print(timing, "FV:", growing_value(100, 0.03, 0.05, 3, "fv", timing))
