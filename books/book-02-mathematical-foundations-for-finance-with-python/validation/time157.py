import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_07 import taylor_changes
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=1100
    for t in (0.,.5,1.,7.):
        for sign in (-1,1):
            for dt in (math.nextafter(-t,-math.inf),-t,math.nextafter(-t,math.inf)):
                remaining=D(t)+D(dt)
                try:
                    row=taylor_changes(100,.125,t,.25,dt,sign<0)
                except ValueError as exc:
                    assert remaining<0 and 'shocked maturity' in str(exc)
                else:
                    assert remaining>=0
                    expected=100*(sign*D('.375')*remaining).exp()
                    base=100*(sign*D('.125')*D(t)).exp()
                    assert math.isclose(row['shocked'],float(expected),rel_tol=2e-15)
                    assert math.isclose(row['exact_change'],float(expected-base),rel_tol=2e-15),(t,dt,sign,row['exact_change'],float(expected-base))
print('24 shocked maturity decisions passed')
