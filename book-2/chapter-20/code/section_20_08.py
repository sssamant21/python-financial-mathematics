"""Illustrative checklist for claims supplied by the caller."""

from typing import Literal, TypedDict

REQUIRED = ("specification", "tests", "mathematical_review", "business_review")


class Checklist(TypedDict):
    checklist_complete: bool
    reasons: list[str]
    tests_reported_passed: bool
    release_approved: Literal[False]


def evaluate_checklist(evidence: object) -> Checklist:
    """Check four records and report the test claim separately."""
    if not isinstance(evidence, dict):
        raise TypeError("evidence must be a dictionary")
    reasons: list[str] = []
    passed = False
    for key in REQUIRED:
        if key not in evidence:
            reasons.append(f"{key}: missing")
            continue
        entry = evidence[key]
        if not isinstance(entry, dict):
            reasons.append(f"{key}: invalid record")
            continue
        status = entry.get("status")
        if type(status) is not str or status not in ("complete", "pending", "failed"):
            reasons.append(f"{key}: missing or invalid status")
        elif status != "complete":
            reasons.append(f"{key}: {status}")
        reference = entry.get("reference")
        referenced = isinstance(reference, str) and bool(reference.strip())
        if not referenced:
            reasons.append(f"{key}: evidence reference missing")
        if key == "tests":
            outcome = entry.get("outcome")
            if type(outcome) is not str or outcome not in (
                "passed",
                "failed",
                "not run",
            ):
                reasons.append("tests: missing or invalid outcome")
            elif status == "complete":
                if outcome == "not run":
                    reasons.append("tests: complete conflicts with not run")
                elif outcome == "passed" and referenced:
                    passed = True
            elif outcome == "passed":
                reasons.append("tests: pass conflicts with incomplete status")
    return {
        "checklist_complete": not reasons,
        "reasons": reasons,
        "tests_reported_passed": passed,
        "release_approved": False,
    }


if __name__ == "__main__":
    print(evaluate_checklist({}))
    sample = {k: {"status": "complete", "reference": f"example-{k}"} for k in REQUIRED}
    for result in ("failed", "passed"):
        sample["tests"]["outcome"] = result
        print(result, evaluate_checklist(sample))
