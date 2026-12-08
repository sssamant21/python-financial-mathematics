import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_07 import taylor_changes
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=150
    # At zero rate and one year the correction factors as 50 dr (dr + 2 sign dt).
    for sign in (-1,1):
        for h in (.1,-.1,2.**-40,-2.**-40):
            root=-sign*h/2
            for dt in (math.nextafter(root,-1),root,math.nextafter(root,1)):
                want=float(50*D(h)*(D(h)+2*sign*D(dt)))
                got=taylor_changes(100,0,1,h,dt,sign<0)['quadratic_correction']
                assert math.isclose(got,want,rel_tol=2e-15),(got,want)
print('24 quadratic cancellation cases passed')
