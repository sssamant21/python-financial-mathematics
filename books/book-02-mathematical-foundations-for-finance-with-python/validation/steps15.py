import sys, math
from decimal import Decimal as D, localcontext
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_02 as lab
diff=lab.centered_rate_difference
from decimal import Decimal as D
for s,fn,partials,key in [(1,lab.future_value,lab.future_partials,'principal'),(-1,lab.present_value,lab.present_partials,'cash_flow')]:
    g=(s*D('0.1')).exp()
    p=partials(1000,.05,2)
    for k,w in [(key,g),('rate',s*2000*g),('time',s*50*g)]:
        assert math.isclose(p[k],float(w),rel_tol=1e-14)
    change=fn(1000,.06,2)-fn(1000,.05,2)
    assert math.isclose(change,float(1000*((s*D('.12')).exp()-g)),rel_tol=1e-13)
    assert change>p['rate']*.01
    for h in (1e-5,1e-6):
        assert math.isclose(diff(fn,1000,.05,2,h),float(s*2000*g),rel_tol=1e-9)
    print(s,p['rate']*.01,change)
