"""Independent analytic reference checks for Book 02 Section 19.5."""

import math
from fractions import Fraction as Q
from collections.abc import Callable
from typing import Any

if not __debug__:
    raise RuntimeError("run with assertions enabled")
from section_19_05 import (
    assessment,
    finite,
    euler,
    exact_account,
    linear_amplification,
    stable_linear_decay,
)


def near(a: float, b: float, rel: float = 1e-11, abs_: float = 1e-10) -> None:
    assert math.isclose(a, b, rel_tol=rel, abs_tol=abs_), (a, b)


def rejects(exc: type[Exception], fn: Callable[..., object], *args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def grid_checks() -> None:
    # Dyadic grids allow an exact geometric-sum reference before state rounding.
    for rate in (-2.0, -0.25, 0.0, 0.125, 0.5):
        for flow in (-16.0, 0.0, 32.0):
            for n in (1, 2, 4, 8, 16, 32, 64, 128):
                factor = 1 + Q(rate) / n
                ref = 128 * factor**n + Q(flow) / n * sum(factor**j for j in range(n))

                def rhs(t: float, y: float) -> float:
                    return rate * y + flow

                result = euler(rhs, 128.0, 1.0, n)
                assert abs(result["final_state"] - float(ref)) <= n * math.ulp(256.0)
                assert result["min_step_size"] == result["max_step_size"] == 1 / n
    for power in range(-30, 31):
        k = 2.0**power
        boundary = 2 / k
        for h in (
            math.nextafter(boundary, 0.0),
            boundary,
            math.nextafter(boundary, math.inf),
        ):
            assert stable_linear_decay(-k, h) == (h < boundary)
    least = math.ulp(0.0)
    assert linear_amplification(-least, least) == 1.0
    assert stable_linear_decay(-least, least)
    rejects(ValueError, euler, lambda t, y: 1e308, 1e308, 2.0, 1)


def run() -> None:
    grid_checks()
    a = assessment()
    exact = 1000 * math.exp(0.1)
    near(a["growth_reference"], exact)
    errors = []
    for n in (10, 20, 40):
        result = a["growth_euler"][str(n)]
        near(result["final_state"], 1000 * (1 + 0.1 / n) ** n)
        near(result["step_size"], 2 / n)
        assert result["status"] == "completed"
        assert (
            result["signed_error"] == result["final_state"] - a["growth_reference"] < 0
        )
        assert result["absolute_error"] == -result["signed_error"]
        errors.append(result["absolute_error"])
    assert errors[2] < errors[1] < errors[0]
    for key, coarse, fine in zip(
        ("10_to_20", "20_to_40"), errors[:-1], errors[1:], strict=True
    ):
        assert 1.98 < a["growth_error_ratios"][key] == coarse / fine < 2
    for step in (0.25, 0.5, 0.75, 1.0, 1.25):
        assert a["decay_states"][str(step)] == [(1 - 2 * step) ** i for i in range(5)]
    row = a["account_euler_40"]
    near(row["final_state"], float(6000 * Q(201, 200) ** 40 - 5000))
    assert (
        row["signed_error"]
        == row["final_state"] - a["account_reference"]
        == -row["absolute_error"]
    )
    near(a["account_reference"], 1000 * math.exp(0.2) + 200 * math.expm1(0.2) / 0.04)
    assert a["account_euler_40"]["final_state"] < a["account_reference"]
    near(exact_account(1000, 0, 200, 5), 2000)
    near(euler(lambda t, y: 0, 123, 2, 10)["final_state"], 123)
    near(euler(lambda t, y: 2 * t, 0, 0, 10)["final_state"], 0)
    near(linear_amplification(-2, 0.25), 0.5)
    near(linear_amplification(-2, 0.75), -0.5)
    near(linear_amplification(-2, 1.25), -1.5)
    assert stable_linear_decay(-2, 0.25)
    assert stable_linear_decay(-2, 0.75)
    assert not stable_linear_decay(-2, 1)
    assert not stable_linear_decay(-2, 1.25)
    rejects(ValueError, euler, lambda t, y: y, 100, -1, 10)
    rejects(ValueError, euler, lambda t, y: y, 100, 1, 0)
    rejects(ValueError, euler, lambda t, y: y, 100, 1, True)
    rejects(ValueError, euler, lambda t, y: float("nan"), 100, 1, 10)
    rejects(ValueError, stable_linear_decay, 2, 0.5)
    rejects(ValueError, linear_amplification, -2, 0)
    rejects(ValueError, finite, float("nan"), "value")
    rejects(TypeError, finite, True, "value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 19.5 independent analytic reference checks")


if __name__ == "__main__":
    run()
