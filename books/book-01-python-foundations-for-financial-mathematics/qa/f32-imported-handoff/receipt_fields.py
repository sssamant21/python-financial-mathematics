"""Reconcile all manifest fields against independently selected fixture rows."""
import json,runpy,hashlib
from pathlib import Path
from fractions import Fraction
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
rows=json.loads(h['raw'])
for i,r in enumerate(h['receipts'],1):
    pair=json.dumps([rows[0],rows[i]],sort_keys=True).encode()
    out,m=h['h']['p']['run_pipeline'](pair,r['cutoff'])
    expected=dict(input_sha256=r['pair_sha256'],output_sha256=r['output_sha256'],
                  record_count=r['record_count'],decision_utc=r['decision_utc'],
                  schema_version=r['schema_version'],**r['reported_environment'])
    # Reconciliation of the retained runtime requires matching its Python version.
    assert m==expected,(m,expected)
    assert hashlib.sha256(pair).hexdigest()==m['input_sha256']
    assert hashlib.sha256(out).hexdigest()==m['output_sha256']
    assert Fraction(json.loads(out)['simple_return'])==[Fraction(3,200),Fraction(1,50)][i-1]
print('Two selected pairs and all eight manifest fields reconciled in the retained environment')
