import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_07 import taylor_changes
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=180
    for sign in (-1,1):
        for x in (2.**-100,math.nextafter(.125,0),.125,math.nextafter(.125,1),math.nextafter(1.,0),1.,math.nextafter(1.,2)):
            for h in (x,-x):
                z=sign*D(h)
                want=float(100*D(sign).exp()*(1+z+z*z/2-z.exp()))
                for dr,dt in (((h,0),(0,h)) if h>=-1 else ((h,0),)):
                    got=taylor_changes(100,1,1,dr,dt,sign<0)['second_order_error']
                    assert math.isclose(got,want,rel_tol=2e-15),(h,got,want)
print('54 single-axis errors passed')
