"""For f(x)=x², error scales by (1-2/B) on an undamped supplied-curvature step."""
from fractions import Fraction as F
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_06 import quasi_newton_step
for b in (.5,1.,1.5,2.,4.):
    expected=1-F(2)/F(b)
    for x in (-3.,3.):
        trial=quasi_newton_step(x,lambda t:2*t,b)
        assert trial==float(F(x)*expected)
        assert ((trial*trial>x*x)-(trial*trial<x*x))==((b<1)-(b>1))
for b in (0.,-1.,math.inf,math.nan):
    try: quasi_newton_step(3,lambda t:2*t,b)
    except ValueError: pass
    else: raise AssertionError(b)
print('Ten full-step and objective comparisons, four invalid curvature rejections passed')
