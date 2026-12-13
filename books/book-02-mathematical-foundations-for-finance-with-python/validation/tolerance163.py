"""An absolute threshold is inclusive; require resolved signs to name curvature."""
from pathlib import Path
from math import nextafter,inf
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_03 import classify_hessian_2x2 as classify
for x in (nextafter(1.,0.),1.,nextafter(1.,inf)):
    for a,c,kind in [(3,x,'positive'),(-3,-x,'negative')]:
        expected=kind+(' definite' if x>1 else ' semidefinite or numerically inconclusive')
        assert classify(a,0,c,1)['category']==expected
    for a,c in ((x,-x),(x,x),(-x,-x)):
        if x<=1: assert classify(a,0,c,1)['category']=='numerically inconclusive',(a,c)
    if x>1: assert classify(x,0,-x,1)['category']=='indefinite'
print("Tolerance equality and adjacent binary64 values passed")
