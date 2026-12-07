import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_04 import valuation_gradient
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=100
    for r,t in [(-800,1),(-400,2),(-350,2),(-1,800)]:
        p=sys.float_info.max
        e=D(r*t).exp()
        want=tuple(map(float,(e,e*D(p)*t,e*D(p)*r)))
        got=valuation_gradient(p,r,t)
        assert all(math.isclose(a,b,rel_tol=1e-14) for a,b in zip(got,want)),(got,want)
print('four gradient triples passed')
