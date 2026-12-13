"""The policy name alone cannot distinguish revisions of its selector module."""
from pathlib import Path
import runpy
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
for r in h['receipts']:
    for value in (None,'0'*64):
        changed=dict(r)
        if value is None: changed.pop('selector_sha256',None)
        else: changed['selector_sha256']=value
        try: h['replay'](h['raw'],changed)
        except ValueError as exc: assert str(exc)=='selector source mismatch'
        else: raise AssertionError('unbound selector accepted')
print('Missing or changed selector pin rejected for both cutoffs')
