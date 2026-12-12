"""Observe whether the supplemental replay crosses the projection boundary."""
from pathlib import Path
from unittest.mock import patch
import json,runpy
s=runpy.run_path(str(Path(__file__).with_name('revision_replay.py')))
rows=s['history']
later=dict(rows[-1],value='106',ingested_at='2026-01-07T13:06:00Z')
for pair in ((rows[-1],later),(later,rows[-1])):
    raw=s['encode'](rows[:-1]+list(pair))
    out=s['replay'](raw,'2026-01-07T13:05:59Z')[2]
    assert json.loads(out)['simple_return']=='0.05'
    with patch.dict(s['ctx'],project=lambda *_: (_ for _ in ()).throw(AssertionError('unexpected projection'))):
        try: s['replay'](raw,'2026-01-07T13:06:00Z')
        except ValueError as exc: assert str(exc)=='ambiguous latest publication'
        else: raise AssertionError('tied releases accepted')
print('Both row orders: eligible winner before cutoff, ambiguity rejected before projection at equality')
