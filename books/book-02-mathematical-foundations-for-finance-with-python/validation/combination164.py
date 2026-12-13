"""Check convex interpolation against the exact represented-input displacement."""
from fractions import Fraction as F
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_04 import convex_combination as mix
u=math.ulp(0.)
for x,y in ((u,u),(-u,-u),(u,3*u),(-sys.float_info.max,sys.float_info.max)):
    for w in (.5,0.,1.,.25,math.nextafter(.5,1.)):
        expected=float(F(y)+F(w)*(F(x)-F(y)))
        got=mix(x,y,w)
        assert got==expected,(x,y,w,got,expected)
for w in (math.nextafter(0.,-1.),math.nextafter(1.,2.),float('nan')):
    try: mix(0,1,w)
    except ValueError: pass
    else: raise AssertionError(w)
print('20 exact-reference combinations and three invalid weights passed')
