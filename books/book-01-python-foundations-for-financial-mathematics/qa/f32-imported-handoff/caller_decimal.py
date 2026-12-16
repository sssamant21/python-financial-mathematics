from decimal import localcontext, Inexact, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
from pathlib import Path
import runpy
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
for rounding in (ROUND_CEILING,ROUND_FLOOR):
    with localcontext() as ctx:
        ctx.prec=1
        ctx.rounding=rounding
        ctx.traps[Inexact]=True
        ctx.clear_flags()
        for receipt,expected in zip(h['receipts'],(Fraction(3,200),Fraction(1,50)),strict=True):
            assert h['replay'](h['raw'],receipt)==expected
        assert not any(ctx.flags.values())
        print(rounding, 'precision 1, Inexact trapped: both receipts matched; caller flags clear')
