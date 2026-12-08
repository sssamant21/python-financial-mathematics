import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_07 import taylor_changes
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=120
    p=2.**-1000
    for z in (720,746,800,1200):
        for sign in (-1,1):
            row=taylor_changes(p,sign*z,1,sign*.25,0,sign<0)
            base=D(p)*D(z).exp()
            shocked=D(p)*(D(z)+D('.25')).exp()
            for key,want in [('base',base),('shocked',shocked),('exact_change',shocked-base)]:
                assert math.isclose(row[key],float(want),rel_tol=2e-15),(key,row[key],float(want))
print('eight extreme growth reports passed')
from section_15_07 import valuation
for z in (1404,1501,1e308):
    assert valuation(0,z,1)==0
    try:
        valuation(p,z,1)
    except ValueError:
        pass
    else:
        raise AssertionError(z)
print('six zero and overflow controls passed')
