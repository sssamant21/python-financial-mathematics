import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_07 import taylor_changes
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=180
    for sign in (-1,1):
        for k in (5,20,40,100):
            h=2.**-k
            row=taylor_changes(100,1,1,h,-h,sign<0)
            # (1+h)(1-h)=1-h²
            base=100*D(sign).exp()
            exact=100*(sign*(1-D(h)**2)).exp()-base
            approx=-sign*base*D(h)**2
            assert row['first_order_change']==0
            for key,want in [('exact_change',exact),('second_order_change',approx),('first_order_error',-exact),('second_order_error',approx-exact)]:
                assert math.isclose(row[key],float(want),rel_tol=2e-15),(key,row[key],float(want))
print('eight opposing Taylor reports passed')
