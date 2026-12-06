import sys, math
from decimal import Decimal as D, localcontext
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_02 as lab
diff=lab.centered_rate_difference
for fn,sign in [(lab.future_value,1),(lab.present_value,-1)]:
    for amount,t in [(0,1),(1,0)]:
        assert diff(fn,amount,0,t,1e-20)==0
    assert math.isclose(diff(fn,1,0,1,1e-5),sign,rel_tol=1e-9)
    try: diff(fn,1,0,1,1e-20)
    except ValueError as e: assert 'indistinguishable' in str(e)
    else: raise AssertionError('false zero slope')
assert diff(lambda a,r,t:r*r,1,0,1)==0
print('two unresolved slopes rejected; seven controls passed')
