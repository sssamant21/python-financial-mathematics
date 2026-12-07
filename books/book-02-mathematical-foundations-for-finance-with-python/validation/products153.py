from decimal import Decimal as D, localcontext
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_03 as lab
for k in (800,-800):
    x=2.**k
    for r,t,dr,dt in [(0,x,1/x,0),(x,0,0,1/x)]:
        for sign in (-1,0,1):
            got=lab.total_differential(x,r,t,0,sign*dr,sign*dt)
            assert got==sign*x
print('12 reciprocal scale products passed')
