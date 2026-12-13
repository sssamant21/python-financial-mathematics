"""Exact expanded polynomial oracle, including inputs whose raw square overflows."""
from fractions import Fraction as F
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_04 import weighted_linear_loss
for x,y in [(2,-1),(math.nextafter(2.,0.),math.nextafter(-1.,0.)),(0,0),(2.**512,-1),(2,1e154),(-3.25,9.125)]:
    a,b=F(x),F(y)
    expected=float(a*a/2+b*b-2*a+2*b+3)
    assert weighted_linear_loss(x,y)==expected,(x,y,expected)
try: weighted_linear_loss(sys.float_info.max,0)
except ValueError: pass
else: raise AssertionError('unrepresentable loss accepted')
print('Six exact expanded-polynomial expectations and overflow rejection passed')
