import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_06 import value,exact_change
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=120
    p=2.**-1000
    for r in (720,746,800,1200):
        base=D(p)*D(r).exp()
        assert value(p,r,1)==float(base),(value(p,r,1),float(base))
        for h in (-.25,.25):
            want=float(D(p)*(D(r)+D(h)).exp()-base)
            assert math.isclose(exact_change(p,r,1,h,0),want,rel_tol=2e-15)
print('four bases and eight changes passed')
for exponent in (1404,1501,1e308):
    assert value(0,exponent,1)==0
    try:
        value(p,exponent,1)
    except ValueError:
        pass
    else:
        raise AssertionError(exponent)
print('three zero and three true overflow controls passed')
