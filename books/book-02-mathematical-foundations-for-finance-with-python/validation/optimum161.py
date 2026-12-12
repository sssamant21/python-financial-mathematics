"""Exact root of the affine pricing residual, rounded once to binary64."""
import math,sys
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_01 import analytic_minimizer
for target in (math.nextafter(1000.,0.),1000.,math.nextafter(1000.,math.inf),1100.,-1000.,sys.float_info.max):
    expected=float((F(target)-1000)/2000)
    got=analytic_minimizer(target)
    assert got==expected,(target,got,expected)
print('Six inverse-price targets agree with exact affine roots')
