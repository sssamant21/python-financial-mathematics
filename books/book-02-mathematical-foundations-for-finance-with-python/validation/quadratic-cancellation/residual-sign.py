"""Exercises 17–18: reversing the residual would preserve the objective."""
import json, subprocess, sys
from pathlib import Path
code=Path(__file__).resolve().parents[2]/'chapter-14/code'
r=json.loads(subprocess.check_output([sys.executable,'-B',code/'section_14_10.py']))
assert r['least_squares_positions']==[8/4,4/2]
assert r['least_squares_residual']==[0,0,5]
assert r['least_squares_half_squared_residual']==25/2
sys.path.insert(0,str(code))
from section_14_06 import diagonal_exposure_svd
for z in (-5,0,5):
    a=diagonal_exposure_svd(4,2,(8,4,z))
    assert tuple(a['signed_residual'])==(0,0,z)
    assert a['half_squared_residual']==z*z/2
print('fixed CLI and three helper signs passed')
