"""At par the constant terms cancel exactly: residual = 1000*t*r."""
import runpy
from pathlib import Path
from fractions import Fraction
m = runpy.run_path(str(Path(__file__).resolve().parents[1] / "chapter-16/code/section_16_08.py"))
for scale in (48, 55, 80):
    for sign in (-1, 1):
        r = sign * 2.0**-scale
        expected = 1000 * Fraction(r)
        rows = [(1, 1000)]
        got, = m["residuals"](r, rows)
        # Published contract subtracts the observation from the displayed model
        # price. Derive each rounded operation from rational arithmetic.
        factor = float(1 + Fraction(r))
        quoted = float(1000 * Fraction(factor))
        reported = Fraction(quoted) - 1000
        assert got == reported
        assert m["gradient"](r, rows) == 1000 * reported
        assert m["weighted_loss"](r, rows, [1]) == reported**2 / 2
        assert expected != reported
        if scale >= 55:
            assert reported == 0 and expected != 0
        print(scale, sign, "model residual", expected, "quoted residual", reported)
