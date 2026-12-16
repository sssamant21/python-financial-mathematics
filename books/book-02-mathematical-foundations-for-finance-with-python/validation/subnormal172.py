from fractions import Fraction as F
from pathlib import Path
import runpy
m=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_02.py'))
for k in range(1,65):
    b=k*2.0**-537
    r=m['optimal_portfolio'](b)
    a,c=map(F,r['weights'])
    # Complete square: 100 V = 11(a-8b/11)^2 + 35b^2/11, b=a+c.
    total=a+c
    q=(11*(a-8*total/11)**2+35*total**2/11)/100
    assert r['variance']==float(q),(k,r['variance'],float(q))
    assert m['value_function'](b)==float(7*F(b)**2/220)
print('64 budgets: variance at reported weights and analytical optimal value matched their separately rounded rational references.')
