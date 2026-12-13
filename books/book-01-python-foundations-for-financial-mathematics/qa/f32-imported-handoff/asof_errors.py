"""Supplemental policy: only an empty eligible set can be skipped."""
import json,runpy
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name('asof_ties.py')))
p,select=h['p'],h['select']
first,last=json.loads(p['example']())
cut=last['available_at']
def process(rows):
    try: row=select(rows,cut)
    except h['NoEligibleRevision']: return None
    return p['run_pipeline'](json.dumps([first,row]).encode(),cut)
assert process([]) is None
assert process([dict(last,available_at='2030-01-01T00:00:00Z')]) is None
for rows in ([dict(last,available_at='bad')],[dict(last,close='bad')],[last,dict(last,close='103')]):
    try: process(rows)
    except ValueError as exc: assert not isinstance(exc,h['NoEligibleRevision'])
    else: raise AssertionError('invalid or ambiguous input silently skipped')
print('Two unavailable cases skipped; malformed timestamp, eligible close and ambiguous tie rejected')
