"""Supplemental one-receipt consumer. Identity is of canonical JSON content."""
from hashlib import sha256
from fractions import Fraction
from pathlib import Path
import json, math, runpy
here=Path(__file__).parent
h=runpy.run_path(str(here/'asof_replay.py'))
consumer=runpy.run_path(str(here/'project19_to_returns.py'))['env']['linked_return']
def consume(raw,receipt):
    value=h['replay'](raw,receipt)
    rate=float(value)
    if not math.isfinite(rate) or rate<=-1 or (value and rate==0):
        raise ValueError('unreportable receipt return')
    identity=json.dumps(receipt,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    return sha256(identity).hexdigest(),consumer([rate])

raw=h['raw']
receipt=h['receipts'][0]
alternative=raw+b'\n'
other=dict(receipt,snapshot_sha256=sha256(alternative).hexdigest())
a,x=consume(raw,receipt)
b,y=consume(alternative,other)
assert x==y==float(Fraction(3,200)) and a!=b
assert consume(raw,dict(reversed(list(receipt.items()))))==(a,x)
for source,wrong in ((raw,other),(alternative,receipt)):
    try: consume(source,wrong)
    except ValueError as exc: assert str(exc)=='snapshot mismatch'
    else: raise AssertionError('swapped receipt accepted')
print('Both returns:',x,'distinct receipt digests:',a,b,'both swaps rejected.')
