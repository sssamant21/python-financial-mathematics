"""Nonzero diagonal (2s,s) has squared energy shares 4/5 and 1/5."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'chapter-14/code'))
from section_14_07 import low_rank_diagonal_exposure as solve
for s in (1.,2.**-537,2.**-540,2.**-600,2.**-1074):
    for rank,want in enumerate((0.,4/5,1.)):
        got=solve(2*s,s,rank)['retained_squared_energy_fraction']
        print(s,rank,got,want,flush=True)
        assert got==want
assert solve(0,0,1)['retained_squared_energy_fraction'] is None
# Exercise the JSON output boundary at the manuscript scale and at zero.
import json
for s in (2.**-600,0.):
    reports=json.loads(json.dumps([solve(2*s,s,k) for k in range(3)],allow_nan=False))
    shares=[r['retained_squared_energy_fraction'] for r in reports]
    assert shares==([0,0.8,1] if s else [None,None,None])
    print('scale',s.hex(),'reported shares',json.dumps(shares))
