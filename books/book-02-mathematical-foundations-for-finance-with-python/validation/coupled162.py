"""Sum squares of the two original residuals without rounding the intermediates."""
from fractions import Fraction as F
from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_02 import coupled_loss
for x in (math.nextafter(2.,0.),2.,math.nextafter(2.,3.)):
    for y in (math.nextafter(1.,0.),1.,math.nextafter(1.,2.)):
        a,b=F(x),F(y)
        want=float((a+b-3)**2+(a-b-1)**2)
        got=coupled_loss(x,y)
        assert got==want,(x,y,got,want)
print('Nine stationary-neighborhood values matched exact residual squares')
