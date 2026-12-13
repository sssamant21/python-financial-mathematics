"""Distinguish matching return bytes from matching the recorded manifest environment."""
import runpy,platform
from pathlib import Path
from fractions import Fraction
from decimal import localcontext,ROUND_DOWN
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
for receipt,want in zip(h['receipts'],(Fraction(3,200),Fraction(1,50)),strict=True):
    recorded=receipt['reported_environment']
    with localcontext() as ctx:
        ctx.prec=3
        ctx.rounding=ROUND_DOWN
        assert h['replay'](h['raw'],receipt)==want
        current={**recorded,'python_version':platform.python_version()}
        def verify(env):
            return h['replay'](h['raw'],{**receipt,'reported_environment':env},match_environment=True)
        assert verify(current)==want
        for field,bad in [('python_version','different'),('decimal_precision',3),('rounding','ROUND_DOWN')]:
            try: verify({**current,field:bad})
            except ValueError as e: assert str(e)=='reported environment mismatch'
            else: raise AssertionError(field)
        if current==recorded: assert verify(recorded)==want
print('Two returns replayed under altered ambient Decimal settings; six environment mismatches rejected')
print('Recorded Python:',recorded['python_version'],'current:',platform.python_version())
