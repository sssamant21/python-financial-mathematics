"""Test layout separately from the raw-byte receipt check, for the retained fixture."""
import hashlib,itertools,json,runpy
from pathlib import Path
from fractions import Fraction
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
base,*history=json.loads(h['raw'])
for rows in itertools.permutations([base,*history]):
    raw=json.dumps(rows).encode()
    for receipt,expected in zip(h['receipts'],(Fraction(3,200),Fraction(1,50)),strict=True):
        bound={**receipt,'snapshot_sha256':hashlib.sha256(raw).hexdigest()}
        if rows[0]==base:
            assert h['replay'](raw,bound)==expected
        else:
            try: h['replay'](raw,bound)
            except ValueError as exc: assert str(exc)=='invalid first-base layout',exc
            else: raise AssertionError('wrong base accepted')
print('4 valid order/cutoff combinations replayed; 8 wrong-base layouts rejected')
