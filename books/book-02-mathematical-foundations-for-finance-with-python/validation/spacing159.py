"""At zero rate the outputs are P and P/2: secant slopes are exact."""
import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_09 import centered_jacobian_column
for p in (1.,2.,1024.,2.**52):
    for width in (.75,1.,1.5,2.5):
        h=width*math.ulp(p)
        got=centered_jacobian_column((p,0,1),0,h)
        assert got==(1.,.5),(p,h,got)
print('16 representable principal perturbation pairs passed')
