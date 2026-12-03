import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_09 import build_report,validate_component_semantics
from section_21_06 import solve
for n in (2**53, -2**54):
    # For identical targets symmetry fixes both weights at 1/2.
    # Twice the exact objective is (2n-1)^2; round only at the end.
    objective=((2*n-1)**2)/2
    a=solve(float(n),float(n))
    assert a["weights"]==(.5,.5) and a["objective"]==objective
    r=build_report()
    r["allocation"].update(a)
    r["allocation"]["inputs"].update(target_a=float(n),target_b=float(n))
    assert validate_component_semantics(r)
    r["allocation"]["objective"]=math.nextafter(objective,math.inf)
    try: validate_component_semantics(r)
    except ValueError: pass
    else: raise AssertionError("accepted one-ULP objective error")
print("two symmetric large-target solutions accepted; both altered objectives rejected")
