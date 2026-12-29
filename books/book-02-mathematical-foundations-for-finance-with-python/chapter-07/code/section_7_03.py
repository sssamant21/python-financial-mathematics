"""Section 7.3: continuity and discontinuity examples."""
import math

from section_7_01 import annuity_factor as annuity_factor
from section_7_02 import approach as approach, finite as finite
from section_7_02 import step as jump, threshold_fee as threshold_fee

__all__ = ["annuity_factor", "approach", "finite", "jump", "threshold_fee",
           "removable", "reciprocal", "oscillating", "continuous_kink"]


def removable(x: float, extended: bool = False) -> float:
    x = finite(x, "x")
    if type(extended) is not bool:
        raise TypeError("extended must be bool")
    if x == 3 and not extended:
        raise ValueError("original expression undefined at x=3")
    return x + 3

def reciprocal(x: float) -> float:
    x = finite(x, "x")
    if x == 2:
        raise ValueError("reciprocal undefined at x=2")
    return 1/(x-2)

def oscillating(x: float) -> float:
    x = finite(x, "x")
    if x == 0:
        raise ValueError("sin(1/x) undefined at x=0")
    angle = 1/x
    if not math.isfinite(angle):
        raise OverflowError("1/x exceeds float range")
    return math.sin(angle)

def continuous_kink(amount: float) -> float:
    amount = finite(amount, "amount")
    if amount < 0:
        raise ValueError("amount must be nonnegative")
    return 0.01*max(amount-1000, 0)

if __name__ == "__main__":
    for label, function, point in (
        ("removable", removable, 3),
        ("jump", jump, 5),
        ("infinite", reciprocal, 2),
        ("fee", threshold_fee, 1000),
        ("kink", continuous_kink, 1000),
    ):
        print(label)
        for row in approach(function, point):
            print(" ", row)
    print("Oscillation on the right and left of zero")
    for k in (1, 10, 100):
        x = 1 / (math.pi/2 + 2*math.pi*k)
        y = 1 / (3*math.pi/2 + 2*math.pi*k)
        for t in (x, y, -x, -y):
            print(f"  x={t:.10g}, sin(1/x)={oscillating(t):.8g}")
    print("annuity-factor zero-rate extension:", annuity_factor(0, 5))
