"""General matrix application and symmetric decomposition have different domains."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_02 import apply,decompose
a=((0,3),(-1,2)); x=(2,-1)
assert apply(a,x)=={"product":(-3,-4),"quadratic_form":-2}
try: decompose(a)
except ValueError: pass
else: raise AssertionError("asymmetric spectral input accepted")
m=sys.float_info.max
# Skew-symmetric A has q=0, but a required product component is -2*m.
# A diagonal m/2 times 2 gives a representable product m but q=2*m.
for matrix,vec in [(((0,m),(-m,0)),(2,0)),(((m/2,0),(0,0)),(2,0))]:
    try: apply(matrix,vec)
    except ValueError: pass
    else: raise AssertionError("overflowing report accepted")
assert apply(((m,0),(0,0)),(1,0))=={"product":(m,0),"quadratic_form":m}
print("Asymmetric action, spectral rejection, two overflow paths and finite boundary passed")
