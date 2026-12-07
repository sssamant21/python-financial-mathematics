import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_06 import value,exact_change
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=120
    for p in (math.ulp(0.),2.**-1000,.5,1.,2.,2.**500):
        x=float((D(sys.float_info.max)/D(p)).ln())
        for z in (math.nextafter(x,0),x,math.nextafter(x,math.inf)):
            want=float(D(p)*D(z).exp())
            try:
                got=value(p,z,1)
            except ValueError:
                assert math.isinf(want),(p,z,want)
            else:
                assert math.isfinite(got) and math.isclose(got,want,rel_tol=1e-15),(p,z,got,want)
print('18 scaled boundary decisions passed')
