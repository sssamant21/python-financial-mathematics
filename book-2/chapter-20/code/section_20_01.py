"""Book 02 Section 20.1: present-value verification lab (draft)."""

import json
from fractions import Fraction
from _valuation_math import finite as finite, scaled_exponential


def present_value(cash_flow: object, continuous_rate: object, years: object) -> float:
    """Value a signed payment at a constant annual continuous rate."""
    flow = finite(cash_flow, "cash_flow")
    rate = finite(continuous_rate, "continuous_rate")
    time = finite(years, "years")
    if time < 0:
        raise ValueError("years must be nonnegative")
    return scaled_exponential(flow, -Fraction(rate) * Fraction(time))


def assess() -> dict[str, object]:
    return {
        "review_questions": [
            "Do currency, rate convention and year fraction match?",
            "Is a deterministic payment and constant rate appropriate?",
        ],
        "gates": [
            "Recorded checks",
            "Independent mathematics and editorial review",
            "Final approval",
        ],
        "zero_rate": present_value(1000, 0, 5),
        "zero_horizon": present_value(1000, 0.05, 0),
        "known_value": present_value(1000, 0.05, 2),
        "negative_rate": present_value(1000, -0.02, 2),
        "additivity_left": present_value(400 + 600, 0.05, 2),
        "additivity_right": present_value(400, 0.05, 2) + present_value(600, 0.05, 2),
        "requirements": {
            "finite_inputs": "source_authored",
            "nonnegative_horizon": "source_authored",
            "analytic_oracle": "source_authored",
            "assumption_review": "pending",
        },
        "runtime_certified": False,
        "independent_review_completed": False,
    }


if __name__ == "__main__":
    print(json.dumps(assess(), indent=2, allow_nan=False))
