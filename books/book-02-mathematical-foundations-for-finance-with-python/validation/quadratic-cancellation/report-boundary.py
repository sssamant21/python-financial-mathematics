"""Representability is required for returned norms, not their squares."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'chapter-14/code'))
from section_14_07 import low_rank_diagonal_exposure as solve
m=sys.float_info.max
from section_14_08 import assessment, frobenius_error
r=assessment()
assert r['low_rank_frobenius_error']==2
assert r['low_rank_retained_squared_energy_fraction']==4/5
for x in (m,2.0**-600):
    for k,error,share in [(1,x,.5),(2,0,1)]:
        a=solve(x,x,k)
        assert frobenius_error(a['original'],a['approximation'])==a['frobenius_error']==error
        assert a['retained_squared_energy_fraction']==share
for a,b in [([[m,0],[0,m]],[[0,0],[0,0]]),([[m]],[[-m]])]:
    try: frobenius_error(a,b)
    except ValueError as e: assert 'Frobenius' in str(e)
    else: raise AssertionError('nonfinite residual accepted')
print('assessment, four scaled reconstructions and two overflow rejections passed')
