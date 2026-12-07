import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_04 import directional_derivative
# V=2x²+2xy+3y² at (1,2): linear coefficient 8u+14v.
for scale in (math.ulp(0.),sys.float_info.min,1.,sys.float_info.max/8):
    for a,b in ((3,4),(-3,-4),(4,-3),(-4,3)):
        got=directional_derivative([[2,1],[1,3]],[1,2],[a*scale,b*scale])
        assert math.isclose(got,(8*a+14*b)/5,abs_tol=4e-15,rel_tol=1e-15),got
print('16 scaled derivatives passed')
