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
u=r['least_squares_residual']
loss=r['exposure_lost_by_compression_at_solution']
assert u==[0,0,5] and loss==[0,4,0]
assert sum(a*b for a,b in zip(u,loss))==0
gap=[t-2*sum(row) for t,row in zip(r['exposure_target'],r['rank_one_exposure_matrix'])]
assert gap==[a+b for a,b in zip(u,loss)]==[0,4,5]
assert sum(x*x for x in gap)/2==20.5

assert r["compressed_target_residual"] == gap
assert r["full_exposure"] == [8,4,0]
assert r["compressed_exposure_at_solution"] == [8,0,0]
assert r["compressed_half_squared_residual"] == 20.5
assert math.isclose(r["compressed_target_residual_norm"],math.sqrt(41),rel_tol=1e-14)
assert r["rank_tolerance"] == 0 and r["exposure_rank"] == 2
print("Compressed target residual, objective, exposures, rank and cutoff passed")
