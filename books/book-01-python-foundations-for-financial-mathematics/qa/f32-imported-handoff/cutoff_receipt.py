"""Move a fixed revision one second either side of a decision; pin pair independently."""
import json, runpy
from hashlib import sha256
from pathlib import Path
from fractions import Fraction
h=runpy.run_path(str(Path(__file__).with_name("asof_replay.py")))
rows=json.loads(h['raw'])
cut='2026-01-07T17:00:00-05:00'
for available,idx in [('21:59:59',2),('22:00:00',2),('22:00:01',1)]:
    rows[2]['available_at']='2026-01-07T'+available+'Z'
    raw=json.dumps(rows).encode()
    pair=json.dumps([rows[0],rows[idx]],sort_keys=True).encode()
    out,m=h['h']['p']['run_pipeline'](pair,cut)
    receipt=dict(h['receipts'][1],cutoff=cut,snapshot_sha256=sha256(raw).hexdigest(),
                 pair_sha256=sha256(pair).hexdigest(),output_sha256=sha256(out).hexdigest())
    expected=Fraction(rows[idx]['close'])/100-1
    assert h['replay'](raw,receipt)==expected
    assert m['decision_utc']=='2026-01-07T22:00:00+00:00'
    print(available,expected)
# An eligible revision cannot authorize using a base price published later.
rows=json.loads(h['raw'])
rows[0]['available_at']='2026-01-07T22:00:01Z'
raw=json.dumps(rows).encode()
receipt=dict(h['receipts'][1],snapshot_sha256=sha256(raw).hexdigest())
try: h['replay'](raw,receipt)
except ValueError as exc: assert str(exc)=='record unavailable at decision time'
else: raise AssertionError('late base admitted')
print('Late base rejected by source before receipt digest reconciliation.')
