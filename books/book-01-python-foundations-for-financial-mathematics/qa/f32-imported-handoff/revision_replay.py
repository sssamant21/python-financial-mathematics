"""Bind the complete synthetic revision history to a replay, including excluded rows."""
import hashlib,json,runpy
from pathlib import Path
ctx=runpy.run_path(str(Path(__file__).with_name('revision_price.py')))
history=[dict(instrument=p['instrument'],effective_date=p['observation_date'],value=p['close'],
              published_at=p['available_at'],ingested_at=p['available_at']) for p in ctx['prices']]
history.append(dict(history[-1],value='105',published_at='2026-01-07T13:00:00Z',ingested_at='2026-01-07T13:05:00Z'))
def encode(x): return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def replay(raw,cutoff):
    if not isinstance(raw,bytes):
        raise ValueError("revision history requires UTF-8 bytes")
    rows=json.loads(raw.decode("utf-8"),object_pairs_hook=ctx['pipe']['no_duplicates'])
    if not isinstance(rows,list):
        raise ValueError("revision history requires a JSON array")
    selected=[ctx['select'](rows,'EXAMPLE',day,cutoff) for day in ('2026-01-05','2026-01-06')]
    if any(row is None for row in selected):
        raise ValueError("required observation unavailable at decision time")
    projected=encode([ctx['project'](s,('observation_date','USD','unadjusted_close')) for s in selected])
    out,manifest=ctx['pipe']['run_pipeline'](projected,cutoff)
    assert manifest['input_sha256']==hashlib.sha256(projected).hexdigest()
    return hashlib.sha256(raw).hexdigest(),projected,out,manifest
raw=encode(history)
early=replay(raw,ctx['cutoff'])
assert early==replay(raw,ctx['cutoff'])
changed=replay(encode(history[:2]+[dict(history[2],value='106')]),ctx['cutoff'])
assert changed[0]!=early[0] and changed[1:]==early[1:]
late=replay(raw,'2026-01-07T13:05:00Z')
assert early[0]==late[0] and early[1]!=late[1]
assert [json.loads(r[2])['simple_return'] for r in (early,late)]==['0.015','0.05']
print('Raw-history and projected-row identities distinguished before and at revision eligibility')
