"""For the identity gradient the threshold product is the squared interval length."""
from pathlib import Path
from fractions import Fraction as F
from math import nextafter,inf
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_06 import scalar_secant_curvature
# The first and third spans round to 1 in binary64 subtraction.
for start in (-2.**-54,0.,2.**-55):
    for a,b in ((start,1.),(1.,start)):
        for threshold in (nextafter(1.,0.),1.,nextafter(1.,inf)):
            accept=(1-F(start))**2>F(threshold)
            try: value=scalar_secant_curvature(a,b,lambda x:x,threshold)
            except ValueError as e:
                assert not accept and str(e)=='nonpositive or insufficient curvature'
            else: assert accept and value==1.
print('18 strict-threshold decisions matched exact squared spans')
