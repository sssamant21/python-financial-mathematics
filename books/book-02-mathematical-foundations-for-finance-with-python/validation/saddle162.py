"""Equal magnitudes lie on the zero contour even if their squares overflow."""
from fractions import Fraction as F
import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_02 import saddle
for x in (2.**512,sys.float_info.max):
    for y in (x,-x):
        assert saddle(x,y)==0
x=2.**512
for y in (math.nextafter(x,0),math.nextafter(x,math.inf)):
    assert saddle(x,y)==float((F(x)-F(y))*(F(x)+F(y)))
for args,exc in [((x,0),ValueError),((True,0),TypeError),((0,math.nan),ValueError)]:
    try: saddle(*args)
    except exc: pass
    else: raise AssertionError(args)
print('Six representable saddle values and three range/domain rejections passed')
