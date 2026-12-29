"""Regression checks for cancellation in approximate quadratic roots."""

import unittest
from decimal import Decimal, localcontext, getcontext, Inexact, ROUND_DOWN
from section_2_05 import approximate_roots


class QuadraticCancellation(unittest.TestCase):
    def test_separated_irrational_roots(self) -> None:
        for a in (1, -1):
            for b in ("1e50", "-1e50"):
                for c in (1, -1):
                    with self.subTest(a=a, b=b, c=c):
                        before = getcontext().copy()
                        actual = approximate_roots(a=a, b=b, c=c, precision=40)
                        self.assertEqual(getcontext().prec, before.prec)
                        with localcontext() as ctx:
                            ctx.prec = 160
                            A, B, C = Decimal(a), Decimal(b), Decimal(c)
                            disc = (B * B - 4 * A * C).sqrt()
                            expected = sorted(
                                ((-B - disc) / (2 * A), (-B + disc) / (2 * A))
                            )
                            self.assertEqual(len(actual), 2)
                            for x, reference in zip(actual, expected, strict=True):
                                self.assertNotEqual(x, 0)
                                self.assertLessEqual(
                                    abs((x - reference) / reference), Decimal("1e-38")
                                )
                                scale = abs(A * x * x) + abs(B * x) + abs(C)
                                self.assertLessEqual(
                                    abs(A * x * x + B * x + C) / scale, Decimal("1e-38")
                                )

    def test_caller_context(self) -> None:
        with localcontext() as ctx:
            ctx.prec = 6
            ctx.Emin = -9
            ctx.Emax = 9
            ctx.rounding = ROUND_DOWN
            ctx.traps[Inexact] = True
            before = repr(ctx)
            for coefficient in ("-2", "-2e-400"):
                with self.subTest(c=coefficient):
                    roots = approximate_roots(a=1, b=0, c=coefficient, precision=40)
                    self.assertEqual(len(roots), 2)
                    self.assertEqual(
                        roots[1],
                        Decimal(
                            "1.414213562373095048801688724209698078570"
                            + ("e-200" if coefficient == "-2e-400" else "")
                        ),
                    )
                    self.assertEqual(repr(ctx), before)
            self.assertEqual(
                approximate_roots(a=9, b=-6, c=1, precision=16),
                (Decimal("0.3333333333333333"),),
            )
            self.assertEqual(repr(ctx), before)

    def test_symmetric_and_exact_classifications(self) -> None:
        roots = approximate_roots(a=1, b=0, c=-2)
        self.assertLessEqual(abs(roots[0] + roots[1]), Decimal("1e-38"))
        self.assertEqual(approximate_roots(a=1, b=-2, c=1), (Decimal(1),))
        self.assertEqual(approximate_roots(a=1, b=0, c=1), ())


if __name__ == "__main__":
    unittest.main()
