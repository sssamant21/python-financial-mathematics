"""Reference checks for the educational replication lab."""

from fractions import Fraction
from itertools import product
from typing import Any
import math
import unittest
from section_21_05 import solve_2x2


class ReplicationChecks(unittest.TestCase):
    def test_worked_solution(self) -> None:
        x = solve_2x2([[1, 1], [1, 2]], [3, 5])["solution"]
        self.assertAlmostEqual(x[0], 1)
        self.assertAlmostEqual(x[1], 2)

    def test_residual(self) -> None:
        r = solve_2x2([[1, 1], [1, 2]], [3, 5])["residual"]
        self.assertTrue(all(abs(v) < 1e-12 for v in r))

    def test_identity(self) -> None:
        self.assertEqual(solve_2x2([[1, 0], [0, 1]], [2, -3])["solution"], (2, -3))

    def test_second_example(self) -> None:
        x = solve_2x2([[1, 1], [1, 3]], [4, 8])["solution"]
        self.assertAlmostEqual(x[0], 2)
        self.assertAlmostEqual(x[1], 2)

    def test_singular_consistent(self) -> None:
        with self.assertRaises(ValueError):
            solve_2x2([[1, 1], [2, 2]], [2, 4])

    def test_singular_inconsistent(self) -> None:
        with self.assertRaises(ValueError):
            solve_2x2([[1, 1], [2, 2]], [2, 5])

    def test_zero_matrix(self) -> None:
        with self.assertRaises(ValueError):
            solve_2x2([[0, 0], [0, 0]], [0, 0])

    def test_shape(self) -> None:
        with self.assertRaises(ValueError):
            solve_2x2([[1, 2]], [1, 2])

    def test_nonfinite(self) -> None:
        with self.assertRaises(ValueError):
            solve_2x2([[math.nan, 0], [0, 1]], [1, 1])

    def test_boolean(self) -> None:
        with self.assertRaises(TypeError):
            solve_2x2([[True, 0], [0, 1]], [1, 1])

    def test_negative_threshold(self) -> None:
        with self.assertRaises(ValueError):
            solve_2x2([[1, 0], [0, 1]], [1, 1], threshold=-1)

    def test_near_singular_screen(self) -> None:
        with self.assertRaises(ValueError):
            solve_2x2([[1, 1], [1, 1 + 1e-14]], [2, 2])

    def test_elimination_grid(self) -> None:
        singular = 0
        for a, b, c, d in product(range(-2, 3), repeat=4):
            matrix = [[a, b], [c, d]]
            y, z = 3, 5
            if abs(c) > abs(a):
                a, b, c, d, y, z = c, d, a, b, z, y
            if not a or d == Fraction(c, a) * b:
                singular += 1
                with self.assertRaises(ValueError):
                    solve_2x2(matrix, [3, 5])
                continue
            factor = Fraction(c, a)
            v = (z - factor * y) / (d - factor * b)
            u = (y - b * v) / a
            result = solve_2x2(matrix, [3, 5])
            self.assertEqual(result["solution"], (float(u), float(v)), matrix)
            h, k = map(Fraction, result["solution"])
            expected = tuple(
                float(i * h + j * k - t) for (i, j), t in zip(matrix, [3, 5])
            )
            self.assertEqual(result["residual"], expected, matrix)
        self.assertEqual(singular, 129)

    def test_threshold_boundary(self) -> None:
        t = 2.0**-40
        for value in (t, math.nextafter(t, math.inf)):
            with self.assertRaises(ValueError):
                solve_2x2([[1, 0], [0, t]], [1, t], threshold=value)
        self.assertEqual(
            solve_2x2([[1, 0], [0, t]], [1, t], threshold=math.nextafter(t, 0))[
                "solution"
            ],
            (1, 1),
        )

    def test_scaling_and_cost(self) -> None:
        for s in (2.0**-500, 1.0, 2.0**500):
            result = solve_2x2([[s, s], [s, 2 * s]], [3 * s, 5 * s])
            self.assertEqual(result["normalized_determinant"], 0.25)
            x, y = result["solution"]
            self.assertEqual(10 * x + 20 * y, 50)

    def test_perturbation(self) -> None:
        delta = 2.0**-30
        for multiplier, expected in [(1, (1.0, 1.0)), (2, (1.5, 0.5))]:
            result = solve_2x2([[1, 1], [1, 1 + multiplier * delta]], [2, 2 + delta])
            self.assertEqual(result["solution"], expected)
            self.assertEqual(result["residual"], (0, 0))

    def test_short(self) -> None:
        self.assertEqual(solve_2x2([[1, 1], [1, 2]], [3, 2])["solution"], (4, -1))

    def test_input_underflow(self) -> None:
        tiny = Fraction(1, 2**1075)
        with self.assertRaises(ValueError):
            solve_2x2([[1, 0], [0, 1]], [tiny, 1])
        with self.assertRaises(ValueError):
            solve_2x2([[1, 0], [0, 1]], [1, 1], threshold=-tiny)
        with self.assertRaises(ValueError):
            solve_2x2([[1, tiny], [0, 1]], [1, 1])

    def test_holding_range(self) -> None:
        for s, t in [(2.0, math.ulp(0.0)), (0.5, 1e308)]:
            with self.assertRaises(OverflowError):
                solve_2x2([[s, 0], [0, s]], [t, 1])

    def test_display_underflow(self) -> None:
        t = math.ulp(0.0)
        result = solve_2x2([[1e308, 0], [0, t]], [1e308, t], threshold=0)
        self.assertEqual(result["normalized_determinant"], 0)
        self.assertEqual(result["solution"], (1, 1))

    def test_unordered(self) -> None:
        bad: Any = {1, 2}
        with self.assertRaises(TypeError):
            solve_2x2([[1, 0], [0, 1]], bad)
        with self.assertRaises(TypeError):
            solve_2x2([bad, [0, 1]], [1, 2])


if __name__ == "__main__":
    unittest.main()
