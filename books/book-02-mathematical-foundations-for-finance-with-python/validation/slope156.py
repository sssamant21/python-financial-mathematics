import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_06 import rate_time_gradient
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=120
    for r,t in [(-746,1),(-1,746),(-375,2),(-2,375)]:
        v=D(r*t).exp()
        assert float(v)==0
        want=(float(v*t),float(v*r))
        got=rate_time_gradient(1,r,t)
        assert got==want,(got,want)
print('four discounted gradients passed')
