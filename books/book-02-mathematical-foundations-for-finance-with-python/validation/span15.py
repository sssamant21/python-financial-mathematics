import sys, math
from decimal import Decimal as D, localcontext
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_02 as lab
diff=lab.centered_rate_difference
identity=lambda a,r,t:r
for r in (1.,-1.):
    for h in (2**-54,2**-53):
        try: diff(identity,1,r,1,h)
        except ValueError: pass
        else: raise AssertionError('collapsed endpoint')
    for h in (3*2**-54,5*2**-54,2**-50):
        slope=diff(identity,1,r,1,h)
        assert slope==1,(r,h,slope)
print('4 collapsed steps rejected; 6 unit slopes')
