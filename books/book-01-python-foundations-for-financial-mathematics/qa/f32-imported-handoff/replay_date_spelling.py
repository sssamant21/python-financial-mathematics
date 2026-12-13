"""Compare direct source parsing with the replay's snapshot-wide date contract."""
from pathlib import Path
import hashlib,json,runpy
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
p=h['h']['p']
for spelling in ('20260106','2026-W02-2'):
    rows=json.loads(h['raw'])
    rows[2]['observation_date']=spelling
    # Direct source sees the changed row when supplied at the later cutoff.
    try: p['run_pipeline'](json.dumps([rows[0],rows[2]]).encode(),h['receipts'][1]['cutoff'])
    except ValueError: pass
    else: raise AssertionError('source accepted noncanonical date')
    # Earlier cutoff skips that price revision but still needs its date for grouping.
    raw=json.dumps(rows).encode()
    receipt={**h['receipts'][0],'snapshot_sha256':hashlib.sha256(raw).hexdigest()}
    try: h['replay'](raw,receipt)
    except ValueError as e: assert str(e)=='invalid observation date'
    else: raise AssertionError(('replay accepted noncanonical date',spelling))
print('Compact and ISO week dates rejected by both contracts')
