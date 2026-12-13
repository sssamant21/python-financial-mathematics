"""§19.14 step 12 design example: model atomic insert-or-compare in memory only."""
import json,runpy
from pathlib import Path
p=runpy.run_path(str(Path(__file__).with_name('project19_contract.py')))['ns']
raw=p['example']()
cutoff='2026-01-07T12:00:00Z'
state={}
def deliver(raw,decision):
    data,m=p['run_pipeline'](raw,decision)  # validation precedes the modeled transaction
    return store_output(data,m)

def store_output(data,m):
    row=json.loads(data)
    key=(m['schema_version'],m['decision_utc'],*(row[k] for k in
        ('instrument','currency','price_type','start_date','end_date')))
    value=(data,json.dumps(m,sort_keys=True))
    if key in state and state[key]!=value: raise ValueError('lineage or output conflict')
    state.setdefault(key,value)
deliver(raw,cutoff)
saved=state.copy()
deliver(raw,cutoff)  # retry after lost acknowledgement
assert state==saved
for changed in (raw+b' ',raw.replace(b'101.50',b'102.00')):
    try: deliver(changed,cutoff)
    except ValueError as exc: assert str(exc)=='lineage or output conflict'
    else: raise AssertionError('conflict accepted')
    assert state==saved
try: deliver(raw,'2026-01-01T00:00:00Z')
except ValueError as exc: assert 'unavailable' in str(exc)
else: raise AssertionError('premature publication')
assert state==saved
print('One logical write after retry; two conflicts and one invalid input left state unchanged')

# Supplemental sink policy: compare supplied provenance even for identical bytes.
data,manifest=p['run_pipeline'](raw,cutoff)
for field,new in [('python_version','other'),('decimal_precision',29),('rounding','ROUND_DOWN')]:
    try: store_output(data,{**manifest,field:new})
    except ValueError as exc: assert str(exc)=='lineage or output conflict'
    else: raise AssertionError(f'changed {field} accepted')
    assert state==saved
store_output(data,dict(reversed(list(manifest.items()))))
assert state==saved
print('Three changed manifest fields rejected; field order is immaterial')
