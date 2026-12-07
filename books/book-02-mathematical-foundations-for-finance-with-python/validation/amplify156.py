import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_06 import exact_change
# expm1(x)/x differs from 1 by less than a binary64 ulp here.
for k in (538,550,600,700):
    h=2.**-k
    for sign in (-1,1):
        got=exact_change(2.**1000,0,0,sign*h,h)
        want=sign*2.**(1000-2*k)
        assert got==want,(got,want)
print('eight amplified changes passed')
