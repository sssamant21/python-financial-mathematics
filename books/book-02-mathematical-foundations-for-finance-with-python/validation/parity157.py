import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_07 import taylor_changes
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=1100
    unit=math.ulp(0.)
    for n in (0,1,2,3,36,37,100,101):
        for sign in (-1,1):
            x=sign*(n+.5)
            want=float((D(x)*D(unit)).exp()-1)
            # Strict convexity puts exp(x)-1 above x for both signs.
            assert want==(n+1 if sign>0 else -n)*unit
            for dr,dt in ((x,unit),(x/2,2*unit)):
                got=taylor_changes(1,0,0,abs(dr),dt,sign<0)['exact_change']
                assert got.hex()==want.hex(),(n,sign,got,want)
print('32 midpoint decisions passed')
