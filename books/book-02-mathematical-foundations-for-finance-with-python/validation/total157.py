import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_07 import taylor_changes
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=120
    # At r=0, t=1 the total factors as 100 dr [sign(1+dt)+dr/2].
    for sign in (-1,1):
        for dt in (-.75,-.25,0,.25):
            root=-2*sign*(1+dt)
            for dr in (math.nextafter(root,-math.inf),root,math.nextafter(root,math.inf)):
                want=100*D(dr)*(sign*(1+D(dt))+D(dr)/2)
                row=taylor_changes(100,0,1,dr,dt,sign<0)
                assert row['second_order_change']==float(want),(row,want)
                exact=100*((sign*D(dr)*(1+D(dt))).exp()-1)
                assert math.isclose(row['second_order_error'],float(want-exact),rel_tol=2e-15)
print('24 total cancellation cases passed')
