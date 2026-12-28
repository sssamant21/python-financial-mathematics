"""Section 7.2: one-sided limits and threshold behavior."""
import math
from collections.abc import Callable, Iterable

Function = Callable[[float], float]
STEPS = (0.1, 0.01, 0.001)


def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} is outside finite float range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x

def step(x: float) -> float:
    x = finite(x, "x")
    return 2.0 if x < 5 else 7.0

def matching_piecewise(x: float) -> float:
    x = finite(x, "x")
    result = x + 1 if x < 2 else 3*x - 3
    if not math.isfinite(result):
        raise OverflowError("piecewise value exceeds float range")
    return result

def threshold_fee(amount: float) -> float:
    a = finite(amount, "amount")
    if a < 0:
        raise ValueError("transaction amount must be nonnegative")
    return 5.0 if a < 1000 else 10.0

def removable(x: float) -> float:
    x = finite(x, "x")
    if x == 3:
        raise ValueError("original expression undefined at x=3")
    return x + 3


def _sample(function: Function, a: float, offset: float) -> tuple[float, float]:
    x = finite(a + offset, "sample input")
    if x == a:
        raise ValueError("step too small to represent a distinct input")
    return x, finite(function(x), "sample output")


def _positive(step_size: float) -> float:
    h = finite(step_size, "step")
    if h <= 0:
        raise ValueError("steps must be positive")
    return h


def one_sided(function: Function, point: float, side: str,
              steps: Iterable[float] = STEPS) -> list[tuple[float, float]]:
    """Evaluate only the requested side of the point."""
    a = finite(point, "point")
    if side not in ("left", "right"):
        raise ValueError("side must be left or right")
    sign = -1 if side == "left" else 1
    return [_sample(function, a, sign * _positive(h)) for h in steps]


def approach(function: Function, point: float, steps: Iterable[float] = STEPS
             ) -> list[tuple[float, float, float, float]]:
    a = finite(point, "point")
    rows = []
    for step_size in steps:
        h = _positive(step_size)
        left, fl = _sample(function, a, -h)
        right, fr = _sample(function, a, h)
        rows.append((left, fl, right, fr))
    return rows


if __name__ == "__main__":
    for label, fn, point in (
        ("step", step, 5),
        ("matching", matching_piecewise, 2),
        ("fee", threshold_fee, 1000),
        ("removable", removable, 3),
    ):
        print(label, "at", point)
        for left, fl, right, fr in approach(fn, point):
            print(f"  left {left:.6f}: {fl:.6f}; right {right:.6f}: {fr:.6f}")
    print("Square root from the right at zero")
    for x, value in one_sided(math.sqrt, 0, "right", (0.01, 0.0001, 0.000001)):
        print(f"  {x:.6f} -> {value:.6f}")
