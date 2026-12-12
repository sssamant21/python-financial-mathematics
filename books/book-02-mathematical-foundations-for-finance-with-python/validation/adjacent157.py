import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_07 import taylor_changes
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=1100
    unit=math.ulp(0.)
    for n in (0,1,2,3,36,37,100,101):
        for direction in (0., math.inf):
            x=math.nextafter(n+.5,direction)
            for sign in (-1,1):
                want=float((sign*D(x)*D(unit)).exp()-1)
                for dr,dt in ((x,unit),(x/2,2*unit)):
                    got=taylor_changes(1,0,0,dr,dt,sign<0)['exact_change']
                    assert got.hex()==want.hex(),(n,x,sign,got,want)
print('64 adjacent rounding decisions passed')
