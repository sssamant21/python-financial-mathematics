"""Exact symmetric difference of the quadratic along (1,-1)."""
import math,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_08 import fully_invested_derivative
def variance(x,y):
    return (4*x*x+2*x*y+9*y*y)/100
center=8/11
for w in (math.nextafter(center,0),center,math.nextafter(center,1)):
    x,y=F(w),F(1-w)
    h=F(1,16)
    expected=(variance(x+h,y-h)-variance(x-h,y+h))/(2*h)
    got=fully_invested_derivative(w,1-w)
    assert got==float(expected),(w,got,float(expected))
print('Three minimum-neighborhood derivative checks passed')
