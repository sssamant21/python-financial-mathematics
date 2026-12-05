"""Verify the public section 14.6 CLI's rank-deficient lab deliverable."""
from pathlib import Path
import subprocess,sys,json
code=Path(__file__).resolve().parents[2]/'chapter-14/code'
p=json.loads(subprocess.check_output([sys.executable,code/'section_14_06.py']))['rank_deficient']
# Ax=(3*x1,0,0): x1=2 fits the first target, x2 is free.
# Among (2,t), t=0 alone minimizes squared position norm 4+t*t.
assert p['rank_at_tolerance']==1 and p['singular_values']==[3,0]
assert p['positions']==[2,0] and p['achieved_exposure']==[6,0,0]
assert p['signed_residual']==[0,4,5] and p['half_squared_residual']==(16+25)/2
assert p['condition_number_full_column_rank'] is None
print("rank 1; minimum-norm positions (2,0); residual (0,4,5); objective 20.5; full-column condition null")
