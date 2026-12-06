"""Nonzero diagonal (2s,s) has squared energy shares 4/5 and 1/5."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'chapter-14/code'))
from section_14_07 import low_rank_diagonal_exposure as solve
for s in (1.,2.**-537,2.**-540,2.**-600,2.**-1074):
    for rank,want in enumerate((0.,4/5,1.)):
        got=solve(2*s,s,rank)['retained_squared_energy_fraction']
        print(s,rank,got,want,flush=True)
        assert got==want
assert solve(0,0,1)['retained_squared_energy_fraction'] is None
# Exercise the JSON output boundary at the manuscript scale and at zero.
import json
for s in (2.**-600,0.):
    reports=json.loads(json.dumps([solve(2*s,s,k) for k in range(3)],allow_nan=False))
    shares=[r['retained_squared_energy_fraction'] for r in reports]
    assert shares==([0,0.8,1] if s else [None,None,None])
    print('scale',s.hex(),'reported shares',json.dumps(shares))

# Rank zero leaves A itself as residual. Divide errors by s BEFORE squaring:
# normalized Frobenius norm = sqrt(4+1), spectral norm = max(2,1).
from decimal import Decimal,localcontext
s=2.**-600
r=solve(2*s,s,0)
assert r['residual']==r['original'] and r['approximation']==((0,0),(0,0),(0,0))
with localcontext() as ctx:
    ctx.prec=80
    oracle=float(Decimal(5).sqrt()*Decimal.from_float(s))
assert r['frobenius_error']==oracle and r['spectral_error']==2*s
print('rank zero normalized errors',r['frobenius_error']/s,r['spectral_error']/s)

# In units of the minimum subnormal, compare the exact squared norm to
# squared half-unit rounding boundaries using integers only (no underflow).
u=2.**-1074
for a,b,nearest in [(2,1,2),(2,2,3),(3,4,5),(0,1,1)]:
    r=solve(a*u,b*u,0)
    assert (2*nearest-1)**2 < 4*(a*a+b*b) < (2*nearest+1)**2
    assert r['frobenius_error']==nearest*u
    assert r['spectral_error']==max(a,b)*u
    print("subnormal units",a,b,"Frobenius",nearest,"spectral",max(a,b))
