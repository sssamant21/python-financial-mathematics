"""Supplemental projection only for a feed explicitly described as daily USD closes."""
import json,runpy
from pathlib import Path
here=Path(__file__).resolve().parent
select=runpy.run_path(str(here/'revision_cutoff.py'))['ns']['select_as_of']
pipe=runpy.run_path(str(here/'project19_contract.py'))['ns']
prices=json.loads(pipe['example']())
cutoff='2026-01-07T12:00:00Z'
def project(row,contract):
    if contract!=('observation_date','USD','unadjusted_close'):
        raise ValueError('explicit daily USD close semantics required')
    return dict(instrument=row['instrument'],observation_date=row['effective_date'].isoformat(),
                close=str(row['value']),currency=contract[1],price_type=contract[2],
                available_at=max(row['published_at'],row['ingested_at']).isoformat())
mapped=[]
for p in prices:
    revision=dict(instrument=p['instrument'],effective_date=p['observation_date'],value=p['close'],
                  published_at=p['available_at'],ingested_at=p['available_at'].replace('22:00','22:05'))
    row=select([revision],p['instrument'],p['observation_date'],cutoff)
    for metadata in (None,('period_end','USD','unadjusted_close'),('observation_date','USD','adjusted_close')):
        try: project(row,metadata)
        except ValueError: pass
        else: raise AssertionError(metadata)
    mapped.append(project(row,('observation_date','USD','unadjusted_close')))
assert all('22:05' in v['available_at'] for v in mapped)
out,_=pipe['run_pipeline'](json.dumps(mapped).encode(),cutoff)
assert json.loads(out)['simple_return']=='0.015'
print('Explicit fixture semantics preserved the 1.5% return; six unsupported mappings refused')
