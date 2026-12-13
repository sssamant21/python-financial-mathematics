"""Reject invalid containers and dates before selecting a vintage."""
import hashlib,json,runpy
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
base,last,*_=json.loads(h['raw'])
cases=[(v,'invalid snapshot layout') for v in (None,{},[],[base],[base,None],[0,last])]
for v in (None,123,'2026-02-30'):
    for i in (0,1):
        rows=[dict(base),dict(last)]
        if v is None: del rows[i]['observation_date']
        else: rows[i]['observation_date']=v
        cases.append((rows,'invalid observation date'))
for value,reason in cases:
    raw=json.dumps(value).encode()
    receipt={**h['receipts'][0],'snapshot_sha256':hashlib.sha256(raw).hexdigest()}
    try: h['replay'](raw,receipt)
    except ValueError as exc: assert str(exc)==reason
    else: raise AssertionError(value)
print('Six container/row and six date errors rejected')
