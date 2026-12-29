"""Reference checks for requirements catalog."""

import unittest
from itertools import product
from section_21_01 import ACCEPTANCE, REQUIREMENTS, pending_record, missing_fields


class RequirementsChecks(unittest.TestCase):
    def test_eight_requirements(self) -> None:
        self.assertEqual(len(REQUIREMENTS), 8)

    def test_ids(self) -> None:
        self.assertEqual(set(REQUIREMENTS), {f"F{i}" for i in range(1, 9)})

    def test_execution_pending(self) -> None:
        self.assertEqual(pending_record()["execution"], "not run")

    def test_review_pending(self) -> None:
        self.assertEqual(pending_record()["independent_review"], "pending")

    def test_approval_pending(self) -> None:
        self.assertEqual(pending_record()["approval"], "pending")

    def test_source_missing(self) -> None:
        self.assertIsNone(pending_record()["source_commit"])

    def test_missing_fields(self) -> None:
        self.assertEqual(
            missing_fields({}),
            [
                "source_commit",
                "input_reference",
                "environment",
                "command",
                "result",
                "working_tree_dirty",
                "exit_code",
            ],
        )

    def test_complete_fields(self) -> None:
        self.assertEqual(
            missing_fields(
                {
                    "source_commit": "abc",
                    "input_reference": "sample-01",
                    "working_tree_dirty": False,
                    "exit_code": 0,
                    "environment": "Python",
                    "command": "python test.py",
                    "result": "record",
                }
            ),
            [],
        )

    def test_partial(self) -> None:
        self.assertNotIn("source_commit", missing_fields({"source_commit": "abc"}))

    def test_fresh_record(self) -> None:
        a, b = pending_record(), pending_record()
        a["requirements"]["F1"] = "changed"
        self.assertNotEqual(a["requirements"]["F1"], b["requirements"]["F1"])

    def test_no_result_claim(self) -> None:
        self.assertIn("result", missing_fields(pending_record()))

    def test_no_approval_claim(self) -> None:
        self.assertNotEqual(pending_record()["approval"], "approved")

    def test_traceability(self) -> None:
        self.assertEqual(set(ACCEPTANCE), {f"A{i}" for i in range(1, 8)})
        self.assertEqual(set().union(*ACCEPTANCE.values()), set(REQUIREMENTS))
        self.assertTrue(all(ACCEPTANCE.values()))
        self.assertEqual(ACCEPTANCE["A7"], ("F8",))

    def test_field_combinations(self) -> None:
        valid: dict[str, object] = dict(
            source_commit="example-id",
            input_reference="case-1",
            environment="Python 3.12",
            command="python example.py",
            result="output.json",
            working_tree_dirty=False,
            exit_code=0,
        )
        for mask in product((False, True), repeat=7):
            data = {k: v for (k, v), include in zip(valid.items(), mask) if include}
            with self.subTest(mask=mask):
                self.assertEqual(set(missing_fields(data)), set(valid) - set(data))

    def test_malformed(self) -> None:
        for key in (
            "source_commit",
            "input_reference",
            "environment",
            "command",
            "result",
        ):
            bad: object
            for bad in ("", "  ", None, False, 0, []):
                self.assertIn(key, missing_fields({key: bad}))
        self.assertIn("exit_code", missing_fields({"exit_code": False}))
        self.assertIn("working_tree_dirty", missing_fields({"working_tree_dirty": 0}))

    def test_failed_run_can_be_documented(self) -> None:
        row = pending_record()
        row["source_commit"] = "fixture"
        row["input_reference"] = "sample"
        row["environment"] = "Python"
        row["command"] = "python example.py"
        row["result"] = "failed.log"
        row["exit_code"] = 2
        row["working_tree_dirty"] = True
        row["execution"] = "failed"
        self.assertEqual(missing_fields(row), [])
        self.assertEqual(row["execution"], "failed")
        self.assertEqual(row["approval"], "pending")


if __name__ == "__main__":
    unittest.main()
