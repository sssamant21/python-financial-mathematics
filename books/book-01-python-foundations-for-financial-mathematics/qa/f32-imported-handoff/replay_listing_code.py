"""An unchanged selector pin must not mask a missing or incorrect listing pin."""
import runpy
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
for receipt in h['receipts']:
    for digest in (None,receipt['selector_sha256']):
        r=dict(receipt)
        if digest is None: r.pop('listing_sha256',None)
        else: r['listing_sha256']=digest
        try: h['replay'](h['raw'],r)
        except ValueError as e: assert str(e)=='listing source mismatch'
        else: raise AssertionError('unbound listing accepted')
print('Two receipts rejected both an absent listing pin and a substituted selector pin')
