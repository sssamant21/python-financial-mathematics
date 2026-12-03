from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_09 import build_report, validate_component_semantics
r=build_report()
source=r["allocation"]["diagnostics"]
policy=r["diagnostic_policy"]["allocation"]
# This is a copied parameter, so the allowable difference is exactly zero.
for a,b,valid in [(0,0.,True),(.125,.125,True),(.125,math.nextafter(.125,1),False),
                  (0,False,False),(False,0,False),(-1,-1,False),
                  ("0","0",False),(math.inf,math.inf,False),(math.nan,math.nan,False)]:
    source["tolerance"]=a; policy["feasibility_tolerance"]=b
    try: validate_component_semantics(r)
    except ValueError: assert not valid,(a,b)
    else: assert valid,("incorrect acceptance",a,b)
for mapping,k in [(source,"tolerance"),(policy,"feasibility_tolerance")]:
    source["tolerance"]=policy["feasibility_tolerance"]=0
    del mapping[k]
    try: validate_component_semantics(r)
    except ValueError: pass
    else: raise AssertionError(("missing field accepted",k))
print("two matching finite nonnegative policies accepted; nine invalid pairs or missing fields rejected")
