"""Both KKT gradient components at (8b/11,3b/11) equal 7b/110."""
from pathlib import Path
from fractions import Fraction as F
import math,runpy
m=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_02.py'))
for power in (-600,0,514):
    for sign in (-1,1):
        b=sign*2.0**power
        report=m['optimal_portfolio'](b)
        target=float(-7*F(b)/110)
        assert math.isclose(report['multiplier'],target,rel_tol=3e-16),(power,sign,report,target)
        rr=m['residuals'](*report['weights'],report['multiplier'],b)
        assert max(map(abs,rr['stationarity']))<=4*math.ulp(target)
        print(power,sign,report['multiplier'])
assert m['optimal_portfolio'](0)['multiplier']==0
