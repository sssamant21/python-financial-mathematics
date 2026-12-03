"""diag(1, ±1/4) has absolute normalized determinant exactly 1/4."""
from pathlib import Path
from math import nextafter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_09 import build_report, validate_component_semantics
for sign in (1,-1):
    for t, allowed in ((nextafter(.25,0),True),(.25,False),(nextafter(.25,1),False)):
        r = build_report()
        s = r["replication"]
        s.update(inputs={"matrix":[[1,0],[0,sign*.25]],"target":[1,sign*.5]},
                 solution=[1,2],residual=[0,0],normalized_determinant=sign*.25,screening_threshold=t)
        r["diagnostic_policy"]["replication"]["screening_threshold"] = t
        try: validate_component_semantics(r)
        except ValueError as e:
            assert not allowed and "screen" in str(e), str(e)
        else: assert allowed, ("accepted screened system",sign,t)
print("six signed one-ULP boundary cases passed")
