import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_06 import exact_change
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=180
    for h in (2.**-40,-2.**-40,2.**-100,-2.**-100):
        for dr,dt in ((h,0),(0,h),(h,-h)):
            want=float(100*(((1+D(dr))*(1+D(dt))).exp()-D(1).exp()))
            got=exact_change(100,1,1,dr,dt)
            assert math.isclose(got,want,rel_tol=2e-15),(got,want)
print('12 tiny changes passed')
