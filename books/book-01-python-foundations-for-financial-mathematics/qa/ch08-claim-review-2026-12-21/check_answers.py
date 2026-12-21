"""Supplemental independent checks on selected worked-answer displays (not native suites)."""
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
import sys
p=next((Path(sys.argv[1])/'chapter-08').glob('8.14-solutions-*'))
s=p.read_text()
a=D(1000)*D("1.05")**20
m=D(1000)*(1+D(".05")/12)**240
checks=[
('Problem 1 indexed A and B', str([int(100*F(v,100)) for v in [100,110,120]]) in s and str([int(100*F(v,200)) for v in [200,160,240]]) in s),
('Problem 11 displayed density heights', all(f'{float(F(n,11)/F(w)):.6f}' in s for n,w in [(2,'0.08'),(2,'0.02'),(3,'0.02'),(4,'0.08')])),
('Problem 11 area',sum(F(n,11) for n in [2,2,3,4])==1),
('Problem 15 terminal payoff arrays',f'{[100*max(x-100,0) for x in [0,96,100,106,120]]}'.replace('2000','2,000') in s and f'{[100*max(100-x,0) for x in [0,96,100,106,120]]}'.replace('10000','10,000') in s),
('Problem 16 year-20 annual/monthly/difference', all(f'{v:,.2f}' in s for v in (a,m,m-a))),
('Problem 17 displayed joint difference', f'{D(1000)*D("1.07")**12-D(1000)*D("1.05")**10:,.2f}' in s),
]
for k,v in checks: print('PASS' if v else 'FAIL',k)
print('TOTAL',sum(v for k,v in checks),'passed',sum(not v for k,v in checks),'failed')
sys.exit(not all(v for k,v in checks))
