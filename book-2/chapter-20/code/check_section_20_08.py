"""Checklist behavior reference checks."""

import unittest
from itertools import product
from fractions import Fraction
from section_20_08 import evaluate_checklist, REQUIRED


def complete() -> dict[str, dict[str, object]]:
    data: dict[str, dict[str, object]] = {
        key: {"status": "complete", "reference": f"record-{key}"} for key in REQUIRED
    }
    data["tests"]["outcome"] = "passed"
    return data


class GateChecks(unittest.TestCase):
    def test_empty(self) -> None:
        self.assertFalse(evaluate_checklist({})["checklist_complete"])

    def test_complete(self) -> None:
        self.assertTrue(evaluate_checklist(complete())["checklist_complete"])

    def test_never_approves(self) -> None:
        self.assertFalse(evaluate_checklist(complete())["release_approved"])

    def test_missing_field(self) -> None:
        data = complete()
        del data["tests"]
        self.assertIn("tests: missing", evaluate_checklist(data)["reasons"])

    def test_pending(self) -> None:
        data = complete()
        data["tests"]["status"] = "pending"
        self.assertIn("tests: pending", evaluate_checklist(data)["reasons"])

    def test_failed(self) -> None:
        data = complete()
        data["tests"]["status"] = "failed"
        self.assertFalse(evaluate_checklist(data)["checklist_complete"])

    def test_no_reference(self) -> None:
        data = complete()
        data["tests"]["reference"] = ""
        self.assertFalse(evaluate_checklist(data)["checklist_complete"])

    def test_blank_reference(self) -> None:
        data = complete()
        data["tests"]["reference"] = "  "
        self.assertFalse(evaluate_checklist(data)["checklist_complete"])

    def test_invalid_entry(self) -> None:
        data: dict[str, object] = dict(complete())
        data["tests"] = None
        self.assertFalse(evaluate_checklist(data)["checklist_complete"])

    def test_wrong_input(self) -> None:
        with self.assertRaises(TypeError):
            evaluate_checklist([])

    def test_multiple_reasons(self) -> None:
        self.assertEqual(len(evaluate_checklist({})["reasons"]), len(REQUIRED))

    def test_reference_type(self) -> None:
        data = complete()
        data["tests"]["reference"] = 1
        self.assertFalse(evaluate_checklist(data)["checklist_complete"])

    def test_complete_failed_run(self) -> None:
        data = complete()
        data["tests"]["outcome"] = "failed"
        report = evaluate_checklist(data)
        self.assertTrue(report["checklist_complete"])
        self.assertFalse(report["tests_reported_passed"])
        self.assertFalse(report["release_approved"])

    def test_unsubstantiated_outcome(self) -> None:
        for outcome in (None, True, "not run", "accepted", "passed "):
            data = complete()
            data["tests"]["outcome"] = outcome
            report = evaluate_checklist(data)
            self.assertFalse(report["tests_reported_passed"])
            self.assertFalse(report["checklist_complete"])
        del data["tests"]["outcome"]
        self.assertFalse(evaluate_checklist(data)["checklist_complete"])

    def test_no_approval_override(self) -> None:
        data: dict[str, object] = dict(complete())
        data["release_approved"] = True
        self.assertFalse(evaluate_checklist(data)["release_approved"])

    def test_state_grid(self) -> None:
        keys = ("specification", "tests", "mathematical_review", "business_review")
        self.assertEqual(REQUIRED, keys)
        states = ("missing", "invalid", "pending", "failed", "blank", "complete")
        for choices in product(states, repeat=4):
            for outcome in ("passed", "failed", "not run"):
                data: dict[str, object] = {}
                for key, state in zip(keys, choices):
                    if state == "missing":
                        continue
                    if state == "invalid":
                        data[key] = None
                        continue
                    entry = {
                        "status": "complete" if state == "blank" else state,
                        "reference": "  " if state == "blank" else key,
                    }
                    if key == "tests":
                        entry["outcome"] = outcome
                    data[key] = entry
                with self.subTest(states=choices, outcome=outcome):
                    result = evaluate_checklist(data)
                    expected = choices == ("complete",) * 4 and outcome != "not run"
                    self.assertEqual(result["checklist_complete"], expected)
                    self.assertEqual(bool(result["reasons"]), not expected)
                    self.assertEqual(
                        result["tests_reported_passed"],
                        choices[1] == "complete" and outcome == "passed",
                    )
                    self.assertIs(result["release_approved"], False)

    def test_status_and_conflict_reasons(self) -> None:
        data = complete()
        data["tests"]["status"] = "failed"
        reasons = evaluate_checklist(data)["reasons"]
        self.assertIn("tests: failed", reasons)
        self.assertIn("tests: pass conflicts with incomplete status", reasons)

    def test_discounting_finding(self) -> None:
        gross = 1 + Fraction(1, 4)
        target = 100 / gross
        defective = 100 * gross
        self.assertEqual((target, defective), (80, 125))
        self.assertEqual((defective - target) / target, Fraction(9, 16))
        self.assertEqual(200 * gross, 2 * defective)


if __name__ == "__main__":
    unittest.main()
