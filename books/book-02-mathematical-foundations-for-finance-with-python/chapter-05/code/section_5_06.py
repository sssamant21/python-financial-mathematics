"""Section 5.6: convergence, stability, and disturbance propagation."""
import math
from decimal import Context, Decimal, localcontext
from fractions import Fraction

from section_5_02 import geometric_term


def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        number = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} exceeds finite float range") from exc
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite")
    return number

def nonnegative_int(value: int, name: str) -> int:
    if type(value) is not int:
        raise TypeError(f"{name} must be an integer")
    if value < 0:
        raise ValueError(f"{name} must be nonnegative")
    return value

def classify(q: float, cash_flow: float = 0) -> str:
    factor = finite(q, "q")
    flow = finite(cash_flow, "cash_flow")
    if abs(factor) < 1:
        return "attracting"
    if abs(factor) > 1:
        return "repelling"
    if factor == 1:
        return "neutral" if flow == 0 else "no_fixed_point"
    return "oscillatory_neutral"

def equilibrium(q: float, cash_flow: float) -> float | None:
    factor = finite(q, "q")
    flow = finite(cash_flow, "cash_flow")
    if factor == 1:
        return None
    value = float(Fraction(flow) / (1 - Fraction(factor)))
    if not math.isfinite(value) or (value == 0 and flow != 0):
        raise OverflowError("equilibrium outside finite float range")
    return value

def deviation(q: float, initial_deviation: float, periods: int) -> float:
    factor = finite(q, "q")
    initial = finite(initial_deviation, "initial_deviation")
    n = nonnegative_int(periods, "periods")
    return geometric_term(initial, factor, n)


def periods_to_tolerance(q: float, initial_deviation: float, tolerance: float) -> int:
    factor = abs(finite(q, "q"))
    initial = abs(finite(initial_deviation, "initial_deviation"))
    eps = finite(tolerance, "tolerance")
    if eps <= 0:
        raise ValueError("tolerance must be positive")
    if factor >= 1:
        raise ValueError("tolerance convergence requires |q| < 1")
    if initial <= eps:
        return 0
    if factor == 0:
        return 1
    # Avoid forming eps / initial in binary64. Check neighboring indices.
    with localcontext(Context(prec=100)):
        a, r, target = map(Decimal.from_float, (initial, factor, eps))
        n = max(1, math.ceil((target.ln() - a.ln()) / r.ln()))

        def reached(k: int) -> bool:
            if k <= 4096:
                return Fraction(initial) * Fraction(factor)**k <= Fraction(eps)
            return a * r**k <= target

        if not reached(n):
            n += 1
        elif reached(n - 1):
            n -= 1
        if not reached(n) or reached(n - 1):
            raise ArithmeticError("could not confirm tolerance boundary")
        return n


def half_life(q: float) -> float:
    factor = abs(finite(q, "q"))
    if not 0 < factor < 1:
        raise ValueError("half-life requires 0 < |q| < 1")
    return math.log(0.5) / math.log(factor)

def shock_effect(q: float, shock: float, shock_period: int, observed_period: int) -> float:
    factor = finite(q, "q")
    amount = finite(shock, "shock")
    k = nonnegative_int(shock_period, "shock_period")
    n = nonnegative_int(observed_period, "observed_period")
    if k < 1:
        raise ValueError("shock_period must be at least one")
    if n < k:
        return 0.0
    return deviation(factor, amount, n - k)

if __name__ == "__main__":
    print("Classification:", classify(0.9, 50))
    print("Equilibrium:", equilibrium(0.9, 50))
    print("Periods to tolerance:",
          periods_to_tolerance(0.9, -400, 10))
    print("Deviation half-life:", half_life(0.9))
