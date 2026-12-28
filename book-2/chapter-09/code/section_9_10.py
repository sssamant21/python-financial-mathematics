"""Section 9.10: cumulative Chapter 09 applied assessment."""
import json
import math
from typing import TypedDict
from section_9_09 import Scenario, project_report
from section_9_07 import call_payoff, call_slopes


class Assessment(TypedDict):
    assessment: str
    baseline_value: float
    duration: float
    convexity: float
    scenarios: list[Scenario]
    in_model_checks_passed: bool
    runtime_certified: bool
    independent_review_completed: bool


def assessment() -> Assessment:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO so assertions are enabled")
    flows: list[tuple[float, float]] = [(120,0.5),(120,1),(120,2),(1120,3)]
    grid = [-100, -50, -25, 0, 25, 50, 100]
    report = project_report(flows, 0.04, grid)
    rows = report["scenarios"]
    assert [row["shock_bp"] for row in rows] == grid
    for row in rows:
        assert row["shock_decimal"] == row["shock_bp"] / 10000
        if row["shock_bp"] == 0:
            assert row["exact_value"] == report["baseline_value"]
            assert row["exact_change"] == row["linear_change"] == row["quadratic_change"] == 0
        else:
            assert row["exact_change"] * row["shock_bp"] < 0
    assert report["convexity"]+1e-12>=report["duration"]**2
    assert all(row["linear_bound_pass"] and row["quadratic_bound_pass"]
               for row in report["scenarios"])
    assert call_slopes(100,100)["left"]==0
    assert call_slopes(100,100)["right"]==1
    assert call_payoff(102,100)==2
    assert math.isclose(25/10000,0.0025)
    return {"assessment":"Chapter 09 cumulative",
            "baseline_value":report["baseline_value"],
            "duration":report["duration"],
            "convexity":report["convexity"],
            "scenarios":report["scenarios"],
            "in_model_checks_passed":True,
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
