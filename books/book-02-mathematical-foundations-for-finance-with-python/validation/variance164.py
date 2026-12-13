"""Exact matrix contraction with the printed decimal covariance matrix."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_04 import portfolio_variance
for x,y in [(0.6,0.4),(3,-1),(2.**-536,2.**-536),(1e154,-1e154),(1.,0.),(0.,1.)]:
    w=tuple(map(F,(x,y)))
    matrix=((4,1),(1,9))
    expected=float(sum(w[i]*matrix[i][j]*w[j]/100 for i in range(2) for j in range(2)))
    assert portfolio_variance(x,y)==expected,(x,y,portfolio_variance(x,y),expected)
try: portfolio_variance(1e308,1e308)
except ValueError: pass
else: raise AssertionError('out-of-range result accepted')
print('Six exact covariance forms and range rejection passed')
