from decimal import Decimal as D, localcontext
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_03 as lab
with localcontext() as ctx:
    ctx.prec=90
    for p in (10.,1000.,2.**50):
        for rate in (.05,-.125):
            for dp in (-p*3,math.nextafter(-p*3,0),math.nextafter(-p*3,-math.inf)):
                want=float((D(dp)+3*D(p))*D(rate).exp())
                got=lab.total_differential(p,rate,1,dp,3,0)
                assert math.isclose(got,want,rel_tol=1e-14),(got,want)
print('18 cancellation checks passed')
