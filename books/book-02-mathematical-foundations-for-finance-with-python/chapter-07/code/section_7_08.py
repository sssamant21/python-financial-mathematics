"""Section 7.8: numerical investigation versus proof."""
import math

from decimal import Context, Decimal, Overflow, localcontext
from section_7_02 import finite as finite
from section_7_06 import exp_quotient as exponential_quotient

__all__ = ["finite", "removable_expression", "removable_stable", "oscillation_sequences",
           "exponential_quotient", "present_value_direct", "present_value_log"]


def removable_expression(x: float) -> float:
    x = finite(x, "x")
    if x == 1:
        raise ValueError("expression undefined at x=1")
    raw = (x*x-1)/(x-1)
    if not math.isfinite(raw):
        raise OverflowError("raw expression overflowed, use removable_stable")
    return raw

def removable_stable(x: float) -> float:
    x = finite(x, "x")
    if x == 1:
        raise ValueError("original expression undefined at x=1")
    return x+1

def oscillation_sequences(n: int) -> tuple[float, float]:
    if type(n) is not int or n < 1:
        raise ValueError("n must be a positive integer")
    x = 1/(2*math.pi*n)
    y = 1/(math.pi/2+2*math.pi*n)
    if not 0 < y < x:
        raise ArithmeticError("sequence points are indistinguishable at float precision")
    return x, y


def _inputs(amount: float, rate: float, periods: int) -> tuple[Decimal, Decimal]:
    c = finite(amount, "amount")
    r = finite(rate, "rate")
    if r <= -1:
        raise ValueError("rate must exceed -1")
    if type(periods) is not int:
        raise TypeError("periods must be an integer")
    if periods < 0:
        raise ValueError("periods must be nonnegative")
    return Decimal(c), Decimal(r)


def _rounded_nonzero(pv: Decimal) -> float:
    result = float(pv)
    if not math.isfinite(result) or not result:
        raise OverflowError("nonzero present value outside float range")
    return result


def present_value_direct(amount: float, rate: float, periods: int) -> float:
    c, r = _inputs(amount, rate, periods)
    if not c or not r or not periods:
        return float(c)
    # Allow enough digits to retain even the smallest binary64 rate in 1+r.
    with localcontext(Context(prec=400)):
        try:
            return _rounded_nonzero(c * (1+r)**(-periods))
        except Overflow as exc:
            raise OverflowError("present value exceeds working range") from exc


def present_value_log(amount: float, rate: float, periods: int) -> float:
    c, r = _inputs(amount, rate, periods)
    if not c or not r or not periods:
        return float(c)
    with localcontext(Context(prec=400)):
        exponent = -periods * (1+r).ln()
        if abs(exponent) > 2000:
            raise OverflowError("present value outside float range")
        return _rounded_nonzero(c * exponent.exp())


if __name__ == "__main__":
    for h in (1e-2, 1e-6, 1e-10):
        print(f"h={h:.1e}, removable raw={removable_expression(1+h):.12f}, stable={removable_stable(1+h):.12f}")
        print(f"  expm1(h)/h={exponential_quotient(h):.12f}")
    for n in (1, 2, 10):
        x, y = oscillation_sequences(n)
        print(f"n={n}: x={x:.9g}, sin(1/x)={math.sin(1/x):.8f}; y={y:.9g}, sin(1/y)={math.sin(1/y):.8f}")
    print("PV direct:", present_value_direct(1000, 0.05, 10))
    print("PV log:", present_value_log(1000, 0.05, 10))
    print("Tiny rate, long horizon:", present_value_direct(1000, 1e-16, 10**16))
    print("Raw vs stable exponential:", (math.exp(1e-16)-1)/1e-16, exponential_quotient(1e-16))
