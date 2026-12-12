"""Independent root-distance oracle for the affine squared-error objective."""
from fractions import Fraction as F
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_01 import residual,loss,gradient
for target in (1100,1200,999):
    root=F(target-1000,2000)
    for r in (math.nextafter(float(root),-math.inf),float(root),math.nextafter(float(root),math.inf)):
        e=2000*(F(r)-root)
        got=(residual(r,target),loss(r,target),gradient(r,target))
        want=tuple(map(float,(e,e*e,4000*e)))
        assert got==want,(r,target,got,want)
print('Nine rate/target pairs matched exact residual, squared loss and gradient')
