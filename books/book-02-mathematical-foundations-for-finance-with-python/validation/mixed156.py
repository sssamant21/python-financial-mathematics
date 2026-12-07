import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_06 import rate_time_hessian
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=100
    for r,t in [(.25,2),(-.75,2),(-.5,2),(-1/3,3),(-.1,10)]:
        z=D(r)*D(t)
        want=float(100*z.exp()*(1+z))
        h=rate_time_hessian(100,r,t)
        assert h[0][1]==h[1][0] and math.isclose(h[0][1],want,rel_tol=1e-14),(r,h,want)
print('five mixed partials passed')
