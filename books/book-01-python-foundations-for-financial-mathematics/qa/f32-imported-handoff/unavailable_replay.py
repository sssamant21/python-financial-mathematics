"""Missing either required observation must stop the supplemental replay."""
import runpy
from pathlib import Path
from unittest.mock import patch
s=runpy.run_path(str(Path(__file__).with_name('revision_replay.py')))
for cutoff in ('2026-01-05T21:59:59Z','2026-01-06T21:59:59Z'):
    with patch.dict(s['ctx'],project=lambda *_: (_ for _ in ()).throw(AssertionError('projection attempted'))):
        try: s['replay'](s['raw'],cutoff)
        except ValueError as exc: assert str(exc)=='required observation unavailable at decision time'
        else: raise AssertionError('unavailable selection accepted')
assert s['replay'](s['raw'],'2026-01-06T22:00:00Z')[2]==s['early'][2]
print('Both incomplete selections stopped before projection; exact availability boundary passed')
