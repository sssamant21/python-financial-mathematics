"""Compare original snapshot bytes and selected-pair bytes at a fixed cutoff."""
from pathlib import Path
import json, hashlib, runpy
from fractions import Fraction
h=runpy.run_path(str(Path(__file__).with_name('asof_ties.py')))
p,select=h['p'],h['select']
first,last=json.loads(p['example']())
future=dict(last,available_at='2026-01-07T22:00:00Z',close='102.00')
cut=last['available_at']
def digest(data): return hashlib.sha256(data).hexdigest()
def evidence(snapshot):
    first,*history=json.loads(snapshot)
    pair=json.dumps([first,select(history,cut)],sort_keys=True).encode()
    out,m=p['run_pipeline'](pair,cut)
    assert m['input_sha256']==digest(pair) and m['output_sha256']==digest(out)
    assert Fraction(json.loads(out)['simple_return'])==Fraction(3,200)
    return digest(snapshot),m['input_sha256'],m['output_sha256']
snap=json.dumps([first,last,future]).encode()
records=[evidence(s) for s in (snap,snap+b'\n',snap.replace(b'102.00',b'105.00'))]
assert len({r[0] for r in records})==3 and len({r[1:] for r in records})==1
assert all(r[0]!=r[1] for r in records)
print('Three distinct snapshots, one selected-pair digest and one output digest')
