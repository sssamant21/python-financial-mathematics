"""An input policy copy is an exact parameter, not a residual with tolerance."""
import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_09 import build_report,validate_component_semantics
r=build_report()
# det([[1,1],[1,2]])/2**2 = 1/4; 1/8 is safely admissible.
r["replication"]["screening_threshold"]=.125
policy=r["diagnostic_policy"]["replication"]
policy["screening_threshold"]=.125
assert validate_component_semantics(r)
for bad in (math.nextafter(.125,0),math.nextafter(.125,1),None,"0.125",False,float("nan")):
    policy["screening_threshold"]=bad
    try: validate_component_semantics(r)
    except ValueError: pass
    else: raise AssertionError(f"accepted conflicting diagnostic threshold {bad!r}")
del policy["screening_threshold"]
try: validate_component_semantics(r)
except ValueError: pass
else: raise AssertionError("missing diagnostic threshold accepted")
print("matched 1/8 accepted; seven inconsistent or missing policy values rejected")
