"""Linear gradients have their stated slope in either endpoint order."""
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_06 import scalar_secant_curvature as curv
m=sys.float_info.max
for x,slope in [(m,1.),(m,.5),(m/2,2.)]:
    for a,b in ((-x,x),(x,-x)):
        assert curv(a,b,lambda t:slope*t)==slope
for a,b,g in [(0.,math.ulp(0.),lambda t:m if t else 0.),(-m,m,lambda t:math.ulp(0.) if t>0 else 0.),(-m,m,lambda t:-t)]:
    try: curv(a,b,g,threshold=0)
    except ValueError: pass
    else: raise AssertionError('invalid or unrepresentable curvature accepted')
print('Six wide-span linear slopes and three domain/range rejections passed')
