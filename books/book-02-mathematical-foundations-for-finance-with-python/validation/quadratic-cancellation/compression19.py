import json, subprocess, sys
from pathlib import Path
code=Path(__file__).resolve().parents[2]/'chapter-14/code'
r=json.loads(subprocess.check_output([sys.executable,'-B',code/'section_14_10.py']))
sys.path.insert(0,str(code))
from section_14_07 import low_rank_diagonal_exposure
a=low_rank_diagonal_exposure(4,2,1)['approximation']
assert [list(row) for row in a]==[[4,0],[0,0],[0,0]]
assert r['rank_one_frobenius_error']==2
assert r['rank_one_retained_squared_energy_fraction']==16/20
# Unit positions along the retained and discarded axes: 100% vs 0% exposure kept.
for j,full,kept in [(0,16,16),(1,4,0)]:
    assert sum(row[j]**2 for row in a)/full==kept/full
print('19 matrix and CLI scalars; 20 axis counterexamples passed')
