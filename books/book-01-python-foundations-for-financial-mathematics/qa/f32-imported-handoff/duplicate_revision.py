"""Check duplicate fields in both eligible and excluded revision records."""
import runpy
from pathlib import Path
from unittest.mock import patch
s=runpy.run_path(str(Path(__file__).with_name('revision_replay.py')))
for index in (0,2):
    record=s['encode'](s['history'][index])
    for field in ('published_at','value'):
        duplicate=b'{"'+field.encode()+b'":"discarded",'+record[1:]
        raw=s['raw'].replace(record,duplicate)
        assert raw!=s['raw']
        with patch.dict(s['ctx'],select=lambda *_: (_ for _ in ()).throw(AssertionError('selection attempted'))):
            try: s['replay'](raw,s['ctx']['cutoff'])
            except ValueError as exc: assert str(exc)=='duplicate JSON key'
            else: raise AssertionError('duplicate accepted')
print('Four ambiguous records rejected before selection')
