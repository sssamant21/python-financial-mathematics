"""Isolate an unavailable observation before invoking the single-pair listing."""
import json,runpy
from fractions import Fraction
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name('asof_ties.py')))
p,select=h['p'],h['select']
first,last=json.loads(p['example']())
delayed=dict(last,instrument='B',available_at='2026-01-07T22:00:00Z',close='97')
for order in [('A','B'),('B','A')]:
    for cut in [last['available_at'],delayed['available_at']]:
        results={}
        for name in order:
            pair=[dict(first,instrument=name),dict(last,instrument=name) if name=='A' else delayed]
            try: selected=[select([r],cut) for r in pair]
            except h['NoEligibleRevision'] as e:
                assert str(e)=='no eligible revision'
                results[name]=None
                continue
            out,_=p['run_pipeline'](json.dumps(selected).encode(),cut)
            results[name]=Fraction(json.loads(out)['simple_return'])
        assert results=={'A':Fraction(3,200),'B':None if cut==last['available_at'] else Fraction(-3,100)}
print('Two cutoffs and two processing orders: eligible pair retained; delayed pair omitted until available')
