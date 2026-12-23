"""Run against the trusted Book 1 manuscript from the book root."""

import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import audit as a


class AnalyzerReport(unittest.TestCase):
    def setUp(self) -> None:
        self.script = a.code(2, 12)[0]
        p = next(Path("chapter-02/solutions").glob("2.13-*.md"))
        self.rank = a.blocks(p.read_text())[-1]
        self.space: dict[str, object] = {}

    def execute(self, code: str) -> str:
        with redirect_stdout(io.StringIO()) as stream:
            exec(code, self.space)
        return stream.getvalue()

    def rerun(self, old: str, new: str) -> str:
        self.assertEqual(self.script.count(old), 1)
        return self.execute(self.script.replace(old, new))

    def test_good_bad_good(self) -> None:
        first = self.execute(self.script)
        report = self.execute(self.rank)
        self.assertEqual(self.space["earliest_year"], 8)
        self.assertIn(
            "Input Validation Errors",
            self.rerun("maximum_years = 20", "maximum_years = True"),
        )
        self.assertEqual(self.space["results"], [])
        with self.assertRaisesRegex(ValueError, "shared validation"):
            self.execute(self.rank)
        self.assertIsNone(self.space["earliest_year"])
        self.assertEqual(self.space["earliest_scenarios"], [])
        self.assertEqual(self.execute(self.script), first)
        self.assertEqual(self.execute(self.rank), report)

    def test_invalid_assumptions_clear_rejections(self) -> None:
        self.rerun('Decimal("0.03")', 'Decimal("NaN")')
        self.assertTrue(self.space["rejections"])
        self.rerun('target_balance = Decimal("100000.00")', "target_balance = None")
        self.assertEqual(self.space["rejections"], [])
        self.assertEqual(self.space["rejected_scenarios"], 0)
        self.assertEqual(self.space["total_scenarios"], 0)

    def test_no_solution(self) -> None:
        self.rerun("maximum_years = 20", "maximum_years = 1")
        self.execute(self.rank)
        self.assertIsNone(self.space["earliest_year"])
        self.assertEqual(self.space["earliest_scenarios"], [])
        self.assertEqual(self.space["target_not_reached_scenarios"], 4)

    def test_period_zero_ties(self) -> None:
        self.rerun('Decimal("100000.00")', 'Decimal("25000.00")')
        self.execute(self.rank)
        self.assertEqual(self.space["earliest_year"], 0)
        self.assertEqual(self.space["earliest_scenarios"], [1, 2, 3, 4])

    def test_rejection_preserves_positions(self) -> None:
        self.rerun('Decimal("0.03")', 'Decimal("-1")')
        self.execute(self.rank)
        self.assertEqual(self.space["rejected_scenarios"], 1)
        self.assertEqual(self.space["earliest_scenarios"], [4])

    def test_last_year_included(self) -> None:
        self.rerun("maximum_years = 20", "maximum_years = 8")
        self.assertEqual(self.space["target_reached_scenarios"], 1)
        self.assertEqual(self.space["target_not_reached_scenarios"], 3)
        self.execute(self.rank)
        self.assertEqual(self.space["earliest_year"], 8)


if __name__ == "__main__":
    unittest.main(verbosity=2)
