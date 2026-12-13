"""Decision-time policy only: validate timestamps before selection, selected payload after."""
import json, runpy
from fractions import Fraction
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name('asof_errors.py')))
p,select,first,last=(h[k] for k in ('p','select','first','last'))
later='2026-01-07T22:00:00Z'
bad=dict(last,available_at=later,close='bad')
for rows in ([last,bad],[bad,last]):
    chosen=select(rows,last['available_at'])
    out,_=p['run_pipeline'](json.dumps([first,chosen]).encode(),last['available_at'])
    assert Fraction(json.loads(out)['simple_return'])==Fraction(3,200)
    chosen=select(rows,later)
    assert chosen==bad
    try: p['run_pipeline'](json.dumps([first,chosen]).encode(),later)
    except ValueError as exc: assert str(exc)=='invalid date or close'
    else: raise AssertionError('bad eligible correction accepted')
    try: select([dict(bad,available_at='invalid'),last],last['available_at'])
    except ValueError as exc: assert str(exc)=='offset-aware timestamp required'
    else: raise AssertionError('unorderable revision skipped')
print('Future close deferred; eligible invalid close rejected; unknown availability rejected')
