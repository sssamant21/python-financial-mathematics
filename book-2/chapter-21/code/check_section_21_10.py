"""Chapter 21 exercise reference checks."""

import math
from decimal import Decimal, localcontext
from fractions import Fraction
import unittest
from section_21_03 import discount_factor, present_value, to_continuous, to_effective
from section_21_04 import central_difference, pv, derivatives, approximations
from section_21_05 import solve_2x2
from section_21_06 import solve, diagnostics, objective
from section_21_07 import transition
from section_21_09 import build_report, validate_component_semantics


class ExerciseChecks(unittest.TestCase):
    def test_continuous_pv(self) -> None:
        self.assertEqual(present_value([(100, 1)], math.log(2), "continuous"), 50)

    def test_effective_pv(self) -> None:
        self.assertEqual(present_value([(125, 1)], 0.25, "effective_annual"), 100)

    def test_conversion(self) -> None:
        self.assertLessEqual(
            abs(to_effective(to_continuous(0.25)) - 0.25), math.ulp(0.25)
        )

    def test_derivatives(self) -> None:
        self.assertEqual(derivatives(100, 0, 2), (-200, 400))

    def test_approximation(self) -> None:
        a, b = approximations(100, 0, 2, 0.01)
        self.assertEqual(a, 98)
        self.assertEqual(b, 98.02)

    def test_replication(self) -> None:
        x = solve_2x2([[1, 1], [1, 2]], [3, 5])["solution"]
        self.assertEqual(x[0], 1)
        self.assertEqual(x[1], 2)

    def test_singular(self) -> None:
        with self.assertRaises(ValueError):
            solve_2x2([[1, 1], [2, 2]], [2, 5])

    def test_allocation(self) -> None:
        r = solve(0.7, 0.2)
        self.assertEqual(r["weights"][0], 0.75)
        self.assertLessEqual(
            abs(Fraction(r["objective"]) - Fraction(1, 200)), Fraction(1, 10**15)
        )

    def test_feasible_not_optimal(self) -> None:
        self.assertTrue(diagnostics(0.5, 0.5)["feasible"])
        self.assertGreater(objective(0.5, 0.5, 0.7, 0.2), solve(0.7, 0.2)["objective"])

    def test_account(self) -> None:
        self.assertEqual(transition(1000, 0, 200, 3), 1600)

    def test_unconstrained(self) -> None:
        self.assertEqual(transition(100, 0, -60, 2), -20)

    def test_pending_report(self) -> None:
        self.assertEqual(build_report()["approval"], "pending")

    def test_cash_flow_boundaries(self) -> None:
        self.assertEqual(present_value([(100, 2)], 0, "continuous"), 100)
        self.assertEqual(present_value([(-25, 0)], 0.05, "continuous"), -25)
        self.assertGreater(discount_factor(-0.05, 1, "continuous"), 1)
        self.assertEqual(present_value([], 0, "continuous"), 0)
        self.assertEqual(present_value([(100, 1), (200, 2)], 0, "continuous"), 300)
        with self.assertRaises(ValueError):
            present_value([], -1, "effective_annual")
        with self.assertRaises(TypeError):
            present_value([(True, 1)], 0, "continuous")

    def test_effective_boundary(self) -> None:
        edge = math.nextafter(-1.0, 0.0)
        self.assertEqual(discount_factor(edge, 1, "effective_annual"), 2.0**53)
        for invalid in (-1, -1.1):
            with self.assertRaises(ValueError):
                to_continuous(invalid)
        with self.assertRaises(OverflowError):
            discount_factor(edge, 20, "effective_annual")

    def test_convention_finding(self) -> None:
        with localcontext() as ctx:
            ctx.prec = 60
            reference = 125 * Decimal("-.25").exp()
        wrong = present_value([(125, 1)], 0.25, "continuous")
        corrected = present_value([(125, 1)], 0.25, "effective_annual")
        self.assertEqual(corrected, 100)
        self.assertLessEqual(abs(wrong - float(reference)), math.ulp(wrong))
        self.assertEqual(round(corrected - wrong, 8), 2.64990212)

    def test_signed_taylor_errors(self) -> None:
        with localcontext() as ctx:
            ctx.prec = 60
            exact = 100 * Decimal("-.02").exp()
            self.assertEqual(pv(100, 0.01, 2), float(exact))
            errors = [Decimal(x) - exact for x in approximations(100, 0, 2, 0.01)]
            self.assertEqual(
                [round(x, 8) for x in errors],
                [Decimal("-.01986733"), Decimal(".00013267")],
            )
        self.assertEqual(Fraction(derivatives(100, 0, 2)[0]) / 10000, Fraction(-1, 50))
        self.assertGreater(derivatives(-100, 0, 2)[0], 0)

    def test_difference_steps(self) -> None:
        coarse, fine = (
            abs(central_difference(100, 0, 2, h) + 200) for h in (0.01, 0.005)
        )
        self.assertTrue(3.99 < coarse / fine < 4.01)
        with self.assertRaises(ValueError):
            central_difference(100, 1, 2, 2.0**-60)

    def test_replication_cost_and_rank(self) -> None:
        result = solve_2x2([[1, 1], [1, 2]], [3, 5])
        x, y = result["solution"]
        self.assertEqual(10 * x + 20 * y, 50)
        self.assertEqual(result["residual"], (0, 0))
        with self.assertRaises(ValueError):
            solve_2x2([[1, 1], [2, 2]], [2, 4])

    def test_small_residual_large_error(self) -> None:
        eps = 2.0**-24
        rows = [[1.0, 1.0], [1.0, 1.0 + eps]]
        target = [2.0, 2.0 + eps]
        self.assertEqual(solve_2x2(rows, target)["solution"], (1, 1))
        self.assertEqual([2 * row[0] - b for row, b in zip(rows, target)], [0, -eps])

    def test_represented_weights(self) -> None:
        d = diagnostics(1.2, -0.2)
        self.assertEqual(d["equality_residual"], -(2.0**-54))
        self.assertEqual(d["long_only_violation"], 0.2)
        self.assertFalse(d["feasible"])
        self.assertEqual(solve(0.7, 0.2)["weights"], (0.75, 0.25))
        self.assertLessEqual(abs(objective(0.5, 0.5, 0.7, 0.2) - 0.13), math.ulp(0.13))

    def test_doubling_and_depletion(self) -> None:
        self.assertLessEqual(
            abs(transition(1000, math.log(2), 0, 1) - 2000), math.ulp(2000.0)
        )
        crossing = Fraction(100, 60)
        self.assertEqual(crossing, Fraction(5, 3))
        self.assertLessEqual(abs(transition(100, 0, -60, crossing)), math.ulp(100.0))

    def test_splitting_and_known_value(self) -> None:
        rate = math.log(2)
        split = present_value([(125, 1), (-25, 1)], rate, "continuous")
        self.assertEqual(split, present_value([(100, 1)], rate, "continuous"))
        self.assertEqual(split, 50)

    def test_decision_record(self) -> None:
        report = build_report()
        self.assertTrue(validate_component_semantics(report))
        self.assertEqual(
            [
                report[k]
                for k in ("validation_execution", "independent_review", "approval")
            ],
            ["not run", "pending", "pending"],
        )


if __name__ == "__main__":
    unittest.main()
