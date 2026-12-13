"""Supplemental selector for one provider, instrument and observation date."""
import json, runpy
from pathlib import Path
from fractions import Fraction
from itertools import permutations
p=runpy.run_path(str(Path(__file__).with_name('project19_contract.py')))['ns']
first,original=json.loads(p['example']())
revised=dict(original,close='102.00',available_at='2026-01-07T22:00:00Z')
class NoEligibleRevision(ValueError):
    pass

def select(rows,cut):
    eligible=[r for r in rows if p['instant'](r['available_at'])<=p['instant'](cut)]
    if not eligible: raise NoEligibleRevision('no eligible revision')
    latest=max(p['instant'](r['available_at']) for r in eligible)
    candidates=[r for r in eligible if p['instant'](r['available_at'])==latest]
    if any(r!=candidates[0] for r in candidates): raise ValueError('ambiguous revision')
    return candidates[0]

for rows in permutations([original,revised,revised]):
    for cut,expected in [(original['available_at'],Fraction(3,200)),(revised['available_at'],Fraction(1,50))]:
        out,_=p['run_pipeline'](json.dumps([first,select(rows,cut)]).encode(),cut)
        assert Fraction(json.loads(out)['simple_return'])==expected
for rows in permutations([original,revised,dict(revised,close='103.00')]):
    try: select(rows,revised['available_at'])
    except ValueError as e: assert str(e)=='ambiguous revision'
    else: raise AssertionError('tie accepted')
print('Latest eligible, identical replay and ambiguous ties checked across input orders')
