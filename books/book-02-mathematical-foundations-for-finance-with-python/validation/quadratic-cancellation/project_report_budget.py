"""Verify selected public JSON fields from the Section 14.9 CLI."""
import json,math,subprocess,sys
from pathlib import Path
code=Path(__file__).resolve().parents[2]/"chapter-14/code"
subprocess.run([sys.executable,code/"check_section_14_09.py"],check=True)
p=json.loads(subprocess.check_output([sys.executable,code/"section_14_09.py"]))
# Drop second coordinate of diag(4,2) applied to positions (2,2).
assert p["exposure_lost_by_compression_at_solution"]==[0,4,0]
loss,bound=p["compression_exposure_error_norm"],p["compression_exposure_error_bound"]
assert loss==4 and math.isclose(bound**2,32,abs_tol=1e-10,rel_tol=1e-10)
assert loss<=bound and p["runtime_certified"] is False and p["independent_review_completed"] is False
print("reported loss",loss,"bound",bound,"bound squared oracle 32")
