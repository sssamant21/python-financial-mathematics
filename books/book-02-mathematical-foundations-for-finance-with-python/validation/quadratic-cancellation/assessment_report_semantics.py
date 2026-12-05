"""Cross-check two emitted reports against independent exposure geometry."""
import json,subprocess,sys
from pathlib import Path
code=Path(__file__).resolve().parents[2]/"chapter-14/code"
subprocess.run([sys.executable,code/"check_section_14_10.py"],check=True)
p,a=(json.loads(subprocess.check_output([sys.executable,code/f"section_14_{i}.py"])) for i in ("09","10"))
for report in (p,a):
    assert report["least_squares_residual"]==[0,0,5]
    assert report["least_squares_half_squared_residual"]==25/2
    assert report["rank_one_frobenius_error"]==2
    assert report["rank_one_retained_squared_energy_fraction"]==16/20
assert p["exposure_lost_by_compression_at_solution"]==[0,4,0]
print("Unreachable target component 5; least-squares objective 12.5; dropped matrix entry 2; lost exposure 4 at position 2; retained energy 0.8")
