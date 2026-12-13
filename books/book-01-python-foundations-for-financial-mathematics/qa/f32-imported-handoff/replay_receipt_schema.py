"""Check the fixture receipt's five prerequisites before processing its snapshot."""
import runpy
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
receipt=h['receipts'][0]
cases=[None,[],{}]
for key in ('policy','cutoff','snapshot_sha256','pair_sha256','output_sha256'):
    cases.extend([{k:v for k,v in receipt.items() if k!=key},
                  {**receipt,key:None},{**receipt,key:' '}])
for key in ('snapshot_sha256','pair_sha256','output_sha256'):
    cases.extend([{**receipt,key:'a'*63},{**receipt,key:'z'*64}])
for bad in cases:
    try: h['replay'](h['raw'],bad)
    except ValueError as exc: assert str(exc)=='invalid replay receipt',exc
    else: raise AssertionError(bad)
print(f'{len(cases)} incomplete or malformed receipts rejected')
# Changing only the timestamp spelling must preserve the same selected bytes.
from fractions import Fraction
for day,(r,expected) in enumerate(zip(h['receipts'],(Fraction(3,200),Fraction(1,50)),strict=True),6):
    for cutoff in (f'2026-01-{day:02}T17:00:00-05:00',f'2026-01-{day+1:02}T03:30:00+05:30'):
        assert h['replay'](h['raw'],{**r,'cutoff':cutoff})==expected
    for cutoff in ('not a timestamp',r['cutoff'][:-1]):
        try: h['replay'](h['raw'],{**r,'cutoff':cutoff})
        except ValueError as exc: assert str(exc)=='offset-aware timestamp required'
        else: raise AssertionError(cutoff)
print('Four equivalent-offset replays and four invalid cutoff rejections passed')
