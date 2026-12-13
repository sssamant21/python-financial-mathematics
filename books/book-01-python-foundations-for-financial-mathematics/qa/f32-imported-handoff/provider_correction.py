"""Compare two supplied vintages; the listing does not select a vintage."""
from pathlib import Path
import json, runpy
from fractions import Fraction
p=runpy.run_path(str(Path(__file__).with_name('project19_contract.py')))['ns']
raw=p['example']()
cut='2026-01-08T00:00:00Z'
corrected=raw.replace(b'101.50',b'102.00').replace(b'2026-01-06T22',b'2026-01-07T22')
old,m=p['run_pipeline'](raw,cut)
new,n=p['run_pipeline'](corrected,cut)
assert Fraction(json.loads(old)['simple_return'])==Fraction(3,200)
assert Fraction(json.loads(new)['simple_return'])==Fraction(1,50)
assert {k for k in m if m[k]!=n[k]}=={'input_sha256','output_sha256'}
try: p['run_pipeline'](corrected,'2026-01-06T23:00:00Z')
except ValueError as e: assert 'unavailable' in str(e)
else: raise AssertionError('future correction accepted')
print('Two eligible vintages distinguished by hashes; future correction rejected')
