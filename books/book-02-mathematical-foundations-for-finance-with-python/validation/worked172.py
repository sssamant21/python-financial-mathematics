"""Reconcile the CLI report with the unit-budget reduced quadratic."""
import json,subprocess,sys,math
from fractions import Fraction as F
from pathlib import Path
code=Path(__file__).resolve().parents[1]/'chapter-17/code'
r=json.loads(subprocess.check_output([sys.executable,code/'section_17_02.py']))
# Substitution w2=1-x gives (11x²-16x+9)/100.
x=F(16,22); y=1-x; v=(11*x*x-16*x+9)/100
s=r['solution']
assert s['weights']==[float(x),float(y)]
assert abs(s['variance']-float(v))<=math.ulp(float(v))
assert s['multiplier']==float(-2*v) and r['value_derivative']==float(2*v)
assert r['tangent_curvature']==22/100
a,b=map(F,s['weights']); l=F(s['multiplier'])
assert r['residuals']==dict(feasibility=float(a+b-1),stationarity=[float((8*a+2*b)/100+l),float((2*a+18*b)/100+l)])
print('Unit budget: weights',x,y,'variance',v,'multiplier',-2*v,'reported residuals',r['residuals'])
subprocess.run([sys.executable,code/'check_section_17_02.py'],check=True)
