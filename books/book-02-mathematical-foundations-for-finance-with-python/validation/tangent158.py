"""The contour normal is proportional to (4x+y,x+9y)."""
import math, sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_08 import iso_variance_slope
for k in (1,5,-5,19):
    x=9.*k
    for u in (x, math.nextafter(x,-math.inf), math.nextafter(x,math.inf)):
        den=F(u)-9*k
        if den:
            assert iso_variance_slope(u,-k)==float(-(4*F(u)-k)/den)
        else:
            try: iso_variance_slope(u,-k)
            except ValueError: pass
            else: raise AssertionError(('vertical tangent accepted',u,-k))
print('4 vertical tangents and 8 adjacent finite slopes passed')
