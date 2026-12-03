from math import nextafter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_09 import build_report,validate_component_semantics
# One upward step at 1/4 is 2^-54. Binary64 addition to 3/4 hides it.
delta=2**-54
for tolerance,expected in ((nextafter(delta,0),False),(delta,True),(nextafter(delta,1),True)):
    r=build_report()
    a=r["allocation"]; a["weights"]=(.75,nextafter(.25,1))
    diag=a["diagnostics"]; diag.update(equality_residual=delta,tolerance=tolerance,feasible=expected)
    r["diagnostic_policy"]["allocation"]["feasibility_tolerance"]=tolerance
    assert validate_component_semantics(r)
    for field,bad in (("feasible",not expected),("feasible",int(expected)),("equality_residual",0),("long_only_violation",delta)):
        original=diag[field]; diag[field]=bad
        try: validate_component_semantics(r)
        except ValueError: pass
        else: raise AssertionError(("accepted inconsistent diagnostic",field,bad))
        diag[field]=original
print("three tolerance boundary reports accepted; twelve altered diagnostics rejected")
