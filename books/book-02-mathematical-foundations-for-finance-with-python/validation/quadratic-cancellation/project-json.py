"""Independent CLI oracle: positions (8/4,4/2); third target unreachable."""
import json, math, subprocess, sys
from pathlib import Path
src=Path(__file__).resolve().parents[2]/'chapter-14/code/section_14_09.py'
r=json.loads(subprocess.check_output([sys.executable,'-B',src]))
json.dumps(r,allow_nan=False)
assert r['rank_one_exposure_matrix']==[[4,0],[0,0],[0,0]]
assert r['rank_one_spectral_error']==r['rank_one_frobenius_error']==2
assert r['rank_one_retained_squared_energy_fraction']==16/20
assert r['compression_exposure_error_norm']==4
assert math.isclose(r['compression_exposure_error_bound'],math.sqrt(32),rel_tol=1e-15)
assert r['runtime_certified'] is r['independent_review_completed'] is False
print('project JSON passed')
