"""Evaluate the defining Jensen difference using exact rational arithmetic."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_04 import convexity_gap,quadratic
for x,y in [(2**52,2**52+1),(-3,9),(1e200,1e200)]:
    for w in (.5,.25,0.,1.):
        a,b,t=map(F,(x,y,w))
        expected=t*a*a+(1-t)*b*b-(t*a+(1-t)*b)**2
        actual=convexity_gap(quadratic,x,y,w)
        assert actual==float(expected),(x,y,w,actual,float(expected))
print('12 exact Jensen differences matched')
