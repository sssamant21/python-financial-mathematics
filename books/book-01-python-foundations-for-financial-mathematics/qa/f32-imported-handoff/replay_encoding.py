"""Decode the whole snapshot before deciding which observations are eligible."""
import hashlib,json,runpy
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
base,eligible,future=map(json.dumps,json.loads(h['raw']))
for token in (b'NaN',b'Infinity',b'-Infinity',b'"\xff"'):
    row=future.encode().replace(b'"102.00"',token)
    assert row!=future.encode()
    snapshot=b'['+b','.join([base.encode(),eligible.encode(),row])+b']'
    pair=b'['+base.encode()+b','+row+b']'
    receipt={**h['receipts'][0],'snapshot_sha256':hashlib.sha256(snapshot).hexdigest()}
    expected='invalid UTF-8 or JSON' if token.startswith(b'"') else 'nonstandard JSON constant: '+token.decode()
    for call in (lambda:h['h']['p']['run_pipeline'](pair,receipt['cutoff']),lambda:h['replay'](snapshot,receipt)):
        try: call()
        except ValueError as exc: assert str(exc)==expected,(expected,str(exc))
        else: raise AssertionError('invalid serialization accepted')
print('Invalid UTF-8 and three nonstandard constants rejected by source and replay')
