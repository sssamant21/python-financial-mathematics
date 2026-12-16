from fractions import Fraction
from pathlib import Path
import runpy,math
m=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_01.py'))
for b in (-1,math.nextafter(-1,0),math.nextafter(-1,-2)):
    for x,y in [(2,b),(b,2)]:
        expected=Fraction(x)+Fraction(y)-1
        r=m['feasibility'](x,y,tolerance=0)
        assert r['equality_residual']==expected,(x,y,r['equality_residual'],expected)
        assert not r['feasible'] and r['maximum_inequality_violation']>=1
        print(x,y,expected)
