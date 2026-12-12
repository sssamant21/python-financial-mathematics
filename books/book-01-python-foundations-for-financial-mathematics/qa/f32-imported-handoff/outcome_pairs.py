"""Reconcile six known slots through the existing supplemental importer."""
import json,runpy
from pathlib import Path
ctx=runpy.run_path(str(Path(__file__).resolve().parents[1]/'f32-repeated-rates/review.py'))
rows=ctx['rows'][::-1]
verify=ctx['verify']
verify(json.dumps(rows).encode())
count=0
for i,row in enumerate(rows):
    hit=row[4] is not None
    other_year=None if hit else 1
    other_outcome='Target not reached' if hit else 'Target reached within 10 years'
    for year,outcome in ((other_year,row[6]),(row[4],other_outcome),(other_year,other_outcome)):
        altered=[r.copy() for r in rows]
        altered[i][4],altered[i][6]=year,outcome
        try: verify(json.dumps(altered).encode())
        except ValueError as exc: assert str(exc)=='incorrect or missing association'
        else: raise AssertionError((i,year,outcome))
        count+=1
assert count==18
print('Six valid slots reconciled; eighteen decision mutations rejected')
