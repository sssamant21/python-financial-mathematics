from decimal import Decimal as D, localcontext
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_03 as lab
with localcontext() as ctx:
    ctx.prec=140
    for h in [s*x for s in (-1,1) for x in (math.nextafter(.01,0),.01,math.nextafter(.01,1))]:
        for r in (0.,.125):
            want=float((1-D(h))*(D(r)+D(h)).exp()-D(r).exp())
            got=lab.scenario_change(1,r,1,-h,h,0)
            assert want<0 and math.isclose(got,want,rel_tol=1e-13),(got,want)
print('12 boundary shocks passed')
