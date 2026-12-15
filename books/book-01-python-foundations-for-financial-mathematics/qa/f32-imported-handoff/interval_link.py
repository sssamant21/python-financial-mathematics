"""Supplemental continuity gate for sequential pairs of actual §19.14 inputs."""
import json,math,runpy
from pathlib import Path
from decimal import Decimal
ctx=runpy.run_path(str(Path(__file__).with_name('project19_to_returns.py')))
first=ctx['rows']
second=[first[1],ctx['last']]
def link(pairs):
    rates=[]
    prior=None
    for pair in pairs:
        raw=json.dumps(pair).encode()
        data,_=ctx['project']['run_pipeline'](raw,'2026-01-10T22:00:00Z')
        def endpoint(row):
            return tuple(row[k] for k in ('instrument','currency','price_type','observation_date'))+(Decimal(row['close']),ctx['project']['instant'](row['available_at']))
        if prior is not None and endpoint(pair[0])!=prior:
            raise ValueError('interval boundary mismatch')
        prior=endpoint(pair[1])
        reported=Decimal(json.loads(data)['simple_return'])
        rate=float(reported)
        if rate <= -1:
            raise ValueError("positive ending wealth lost at handoff")
        if not math.isfinite(rate) or (reported!=0 and rate==0):
            raise ValueError('return outside binary64 handoff range')
        rates.append(rate)
    return ctx['env']['linked_return'](rates)
assert link([first,second])==ctx['linked']
for altered in ([dict(r,instrument='OTHER') for r in second],
                [dict(second[0],close='102'),second[1]],
                [dict(second[0],observation_date='2026-01-05'),second[1]],
                [dict(second[0],observation_date='2026-01-07'),dict(second[1],observation_date='2026-01-08')]):
    try: link([first,altered])
    except ValueError as exc: assert str(exc)=='interval boundary mismatch'
    else: raise AssertionError('invalid link')
print('Valid chain retained; instrument switch, revised close, overlap and gap rejected')
