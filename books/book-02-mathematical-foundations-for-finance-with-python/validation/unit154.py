import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_04 import unit_direction
for x in (math.ulp(0.),1.,sys.float_info.max/2):
    for sign in (-1,1):
        u=unit_direction((x,sign*x))
        assert math.dist(u,(math.sqrt(.5),sign*math.sqrt(.5)))<1e-15,u
print('six diagonal directions passed')
