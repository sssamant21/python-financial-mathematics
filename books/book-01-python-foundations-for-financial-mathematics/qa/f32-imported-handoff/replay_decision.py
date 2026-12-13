"""Reconcile the selected pair count and canonical decision instant, not snapshot size."""
import runpy
from pathlib import Path
from fractions import Fraction
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
for day,(receipt,want) in enumerate(zip(h['receipts'],(Fraction(3,200),Fraction(1,50)),strict=True),6):
    r={**receipt,'cutoff':f'2026-01-{day+1:02}T03:30:00+05:30'}
    assert h['replay'](h['raw'],r)==want
    for change in ({'record_count':3},{'record_count':2.0},{'decision_utc':'2026-01-01T00:00:00+00:00'}):
        try: h['replay'](h['raw'],{**r,**change})
        except ValueError as exc: assert str(exc)=='decision manifest mismatch'
        else: raise AssertionError(('unverified metadata',change))
print('Two equivalent cutoffs and six altered manifest fields checked')
