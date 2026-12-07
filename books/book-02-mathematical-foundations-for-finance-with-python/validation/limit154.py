import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_04 import valuation_gradient
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=100
    x=float(D(sys.float_info.max).ln())
    for r in (math.nextafter(x,0),x,math.nextafter(x,math.inf)):
        for p in (0.,2**-12,1.):
            e=D(r).exp()
            want=tuple(map(float,(e,e*D(p),e*D(p)*D(r))))
            try:
                got=valuation_gradient(p,r,1)
            except ValueError:
                assert not all(map(math.isfinite,want)),want
            else:
                assert all(math.isfinite(a) and math.isclose(a,b,rel_tol=1e-15) for a,b in zip(got,want))
print('nine overflow decisions passed')
