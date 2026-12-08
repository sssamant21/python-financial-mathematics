import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_06 import value,exact_change
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=160
    limit=D(2)**1024-D(2)**970
    for i in (0,1,2,100):
        p=sys.float_info.max-i*math.ulp(sys.float_info.max)
        x=float((limit/D(p)).ln())
        for r in (math.nextafter(x,0),x,math.nextafter(x,1)):
            exact=D(p)*D(r).exp()
            try:
                got=value(p,r,1)
            except ValueError:
                assert exact>=limit
            else:
                assert exact<limit and got==float(exact)
print('12 tiny-rate decisions passed')
