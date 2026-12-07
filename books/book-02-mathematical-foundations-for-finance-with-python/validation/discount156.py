import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_06 import rate_time_hessian
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=120
    for r,t in [(-746,1),(-1,746),(-375,2),(-2,375)]:
        v=D(r*t).exp()
        assert float(v)==0
        a,b,c=map(float,(v*t*t,v*(1+r*t),v*r*r))
        got=rate_time_hessian(1,r,t)
        assert got==((a,b),(b,c)),(got,a,b,c)
print('four discounted Hessians passed')
