"""Constant and affine functions have zero Jensen gap at exact midpoints."""
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_04 import convexity_gap as gap
u=math.ulp(0.)
for c in (u,-u,sys.float_info.max):
    for w in (.5,.25,.1):
        r=gap(lambda _:c,-1,1,w)
        assert r==0,(c,w,r)
for slope in (u,-u):
    assert gap(lambda z:slope*z,1,5,.5)==0
# The callback receives a rounded midpoint; even identity need not give zero.
x=2.**52
assert gap(lambda z:z,x,x+1,.5)==.5
print('Nine constants, two affine controls and one rounded-midpoint boundary passed')
