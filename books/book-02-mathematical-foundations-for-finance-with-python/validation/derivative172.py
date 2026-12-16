"""Round 7k/110 to the nearest even count of minimum binary64 units."""
import math,runpy
from pathlib import Path
m=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_02.py'))
unit=math.ulp(0.)
for k in range(1,1025):
    q,r=divmod(7*k,110)
    n=q+int(2*r>110 or (2*r==110 and q%2))
    for sign in (-1,1):
        budget=sign*k*unit
        target=math.copysign(n*unit,sign)
        d=m['value_derivative'](budget)
        lam=m['optimal_portfolio'](budget)['multiplier']
        assert d.hex()==target.hex() and lam.hex()==(-target).hex(),(k,sign,d,target)
print('2048 signed budgets: derivative and multiplier matched integer oracle including zero signs.')
