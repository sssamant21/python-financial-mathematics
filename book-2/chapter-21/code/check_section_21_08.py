"""Validation-plan reference checks."""

import math
from fractions import Fraction
import unittest
from section_21_03 import present_value, to_continuous, discount_factor
from section_21_04 import derivatives
from section_21_05 import solve_2x2
from section_21_06 import solve
from section_21_07 import transition
from section_21_08 import make_plan, missing_case_fields


class PlanChecks(unittest.TestCase):
    def test_case_count(self) -> None:
        self.assertEqual(len(make_plan()["cases"]), 6)

    def test_unique_ids(self) -> None:
        ids = [case["id"] for case in make_plan()["cases"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_known_value(self) -> None:
        self.assertIn("known_value", [c["layer"] for c in make_plan()["cases"]])

    def test_boundary(self) -> None:
        self.assertIn("boundary", [c["layer"] for c in make_plan()["cases"]])

    def test_invalid(self) -> None:
        self.assertIn("invalid", [c["layer"] for c in make_plan()["cases"]])

    def test_property(self) -> None:
        self.assertIn("property", [c["layer"] for c in make_plan()["cases"]])

    def test_integration(self) -> None:
        self.assertIn("integration", [c["layer"] for c in make_plan()["cases"]])

    def test_complete_cases(self) -> None:
        for case in make_plan()["cases"]:
            self.assertEqual(missing_case_fields(case), [])

    def test_missing(self) -> None:
        self.assertEqual(missing_case_fields({}), ["id", "layer", "description"])

    def test_invalid_type(self) -> None:
        with self.assertRaises(TypeError):
            missing_case_fields([])

    def test_pending(self) -> None:
        plan = make_plan()
        self.assertEqual(plan["execution"], "not run")
        self.assertEqual(plan["independent_review"], "pending")
        self.assertEqual(plan["approval"], "pending")

    def test_fresh_copy(self) -> None:
        a, b = make_plan(), make_plan()
        a["cases"][0]["id"] = "changed"
        self.assertNotEqual(a["cases"][0]["id"], b["cases"][0]["id"])

    def test_acceptance_policies(self) -> None:
        cases = make_plan()["cases"]
        self.assertEqual(
            {case["id"]: case["layer"] for case in cases},
            {
                "CF-01": "known_value",
                "CF-02": "boundary",
                "CF-03": "invalid",
                "CF-04": "property",
                "INT-01": "integration",
                "CT-01": "known_value",
            },
        )
        for case in cases:
            self.assertTrue(case["acceptance"]["comparison"].strip())
            if case["layer"] in ("property", "integration"):
                self.assertTrue(case["acceptance"]["bound"].strip())
                self.assertTrue(case["acceptance"]["exclusions"].strip())
        cases[0]["acceptance"]["comparison"] = "changed"
        self.assertNotEqual(
            make_plan()["cases"][0]["acceptance"]["comparison"], "changed"
        )

    def test_blank_and_wrong_type(self) -> None:
        self.assertEqual(
            missing_case_fields({"id": "  ", "layer": False, "description": "valid"}),
            ["id", "layer"],
        )

    def test_cf_01(self) -> None:
        actual = present_value([(100, 1)], math.log(2), "continuous")
        self.assertLessEqual(abs(actual - 50), math.ulp(50.0))

    def test_cf_02(self) -> None:
        self.assertEqual(present_value([(100, 0)], 0.05, "continuous"), 100)

    def test_cf_03(self) -> None:
        with self.assertRaises(ValueError):
            present_value([(100, -1)], 0.05, "continuous")

    def test_cf_04(self) -> None:
        # At effective rate 2 each tiny payment discounts to one third of a unit.
        tiny = math.ulp(0.0)
        split = present_value([(tiny, 1), (tiny, 1)], 2, "effective_annual")
        merged = present_value([(2 * tiny, 1)], 2, "effective_annual")
        self.assertEqual((split, merged), (0, tiny))
        # Use rational arithmetic so half a subnormal ULP survives.
        bound = sum(Fraction(math.ulp(x)) for x in (0.0, 0.0, merged, split)) / 2
        self.assertLessEqual(abs(Fraction(split) - Fraction(merged)), bound)

    def test_int_01(self) -> None:
        rate = to_continuous(1)
        self.assertLessEqual(abs(rate - math.log(2)), math.ulp(math.log(2)))
        for r, convention in [(1.0, "effective_annual"), (rate, "continuous")]:
            self.assertLessEqual(
                abs(discount_factor(r, 1, convention) - 0.5), math.ulp(0.5)
            )
            self.assertLessEqual(
                abs(present_value([(100, 1)], r, convention) - 50), math.ulp(50.0)
            )

    def test_ct_01(self) -> None:
        self.assertEqual(transition(1000, 0, 200, 3), 1600)

    def test_other_module_anchors(self) -> None:
        self.assertEqual(derivatives(100, 0, 2), (-200, 400))
        self.assertEqual(solve_2x2([[1, 1], [1, 2]], [3, 5])["solution"], (1, 2))
        result = solve(0.7, 0.2)
        self.assertEqual(result["weights"], (0.75, 0.25))
        self.assertTrue(result["diagnostics"]["feasible"])


if __name__ == "__main__":
    unittest.main()
