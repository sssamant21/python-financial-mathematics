"""Check archived and current mathematical results separately from replay."""
import json
import math
import sys
import unittest
from decimal import Decimal, localcontext
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / "chapter-21/code"))
from section_21_09 import build_report, validate_component_semantics
from section_21_03 import present_value


class DecisionChecks(unittest.TestCase):
    def test_reports(self) -> None:
        archive = json.loads((here / "report.json").read_text(encoding="utf-8"))
        runtime = here.parent / "publication-review/runtime-ch21.json"
        records = json.loads(runtime.read_text(encoding="utf-8"))["commands"]
        (entry,) = [row for row in records if row["command"].endswith("/section_21_09.py")]
        self.assertEqual(entry["return_code"], 0)
        current = json.loads(entry["stdout"])
        self.assertEqual(current, json.loads(json.dumps(build_report(), allow_nan=False)))
        self.assertTrue(validate_component_semantics(current))
        for report in (archive, current):
            self.assertEqual(report["cash_flow"]["value"], 50)
            self.assertEqual(report["sensitivity"]["first_second"], [-200, 400])
            self.assertEqual(report["replication"]["solution"], [1, 2])
            self.assertEqual(report["allocation"]["weights"], [.75, .25])
            self.assertEqual(report["account"]["ending_balance"], 1600)
            self.assertTrue(report["limitations"])
            self.assertEqual(report["independent_review"], "pending")
            self.assertEqual(report["approval"], "pending")

    def test_rate_finding(self) -> None:
        with localcontext() as ctx:
            ctx.prec = 60
            reference = float(Decimal(125) * Decimal("-.25").exp())
        wrong = present_value([(125, 1)], .25, "continuous")
        correct = present_value([(125, 1)], .25, "effective_annual")
        self.assertLessEqual(abs(reference - wrong), math.ulp(reference))
        self.assertEqual(correct, 125 / 1.25)
        self.assertEqual(round(correct - wrong, 8), 2.64990212)


if __name__ == "__main__":
    unittest.main()
