"""Verify weighted affine errors before any term is rounded."""
from fractions import Fraction as F
from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_01 import weighted_loss
tiny=math.ulp(0.)
for rates,weights in [([1/4096]*4,[tiny]*4),([1e306],[tiny]),([.05,.06,1e140],[1e250,1.,tiny])]:
    terms=[F(w)*(2000*F(p))**2 for p,w in zip(rates,weights)]
    expected=float(sum(terms))
    for pp,ww in [(rates,weights),(rates[::-1],weights[::-1])]:
        actual=weighted_loss(pp,[1000]*len(pp),ww)
        assert actual==expected,(actual,expected)
try: weighted_loss([1e306],[1000],[1.])
except ValueError: pass
else: raise AssertionError('unrepresentable loss accepted')
print('Three scales in both orders and final overflow passed')
