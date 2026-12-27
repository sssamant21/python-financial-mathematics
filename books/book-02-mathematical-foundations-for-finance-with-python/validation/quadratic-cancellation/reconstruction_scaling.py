"""Separate illustrative inclusive absolute and relative residual budgets."""
from fractions import Fraction as F
from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_02 import decompose
absolute_results = []
for exponent in (-20,0,20):
    k=2.**exponent
    a=((k,2*k),(2*k,5*k))
    out=decompose(a)
    rec=out["reconstructed_matrix"]
    e2=sum((F(a[i][j])-F(rec[i][j]))**2 for i in range(2) for j in range(2))
    n2=34*F(k)**2
    err=out["reconstruction_error_frobenius"]
    for absolute,relative in [(2.**-50,0.),(0.,2.**-52),(0.,2.**-58)]:
        budget=max(absolute,relative*math.sqrt(float(n2)))
        oracle=e2<=max(F(absolute)**2,F(relative)**2*n2)
        assert (err<=budget)==oracle
        if absolute:
            absolute_results.append(oracle)
        else:
            assert oracle == (relative == 2.**-52)
        print(exponent, err, budget, oracle)
assert absolute_results[0] and not absolute_results[-1]

# Norm of [[3s,0],[0,4s]] is exactly 5s, including s=0.
# Absolute floor 5 ulps at unity, relative factor one ulp at unity.
u=2.**-52
for s, expected in [(0,5),(.5,5),(1,5),(2,10)]:
    a=((3*s,0.),(0.,4*s))
    out=decompose(a)
    rec=out["reconstructed_matrix"]
    err=out["reconstruction_error_frobenius"]
    assert rec==a or all(rec[i][j]==a[i][j] for i in range(2) for j in range(2))
    assert err==0
    budget=max(5*u,math.hypot(*a[0],*a[1])*u)
    assert budget==expected*u
    assert err<=budget and not math.nextafter(budget,math.inf)<=expected*u
    print("scale",s,"actual residual",err,"budget in units of 2^-52",expected)

# Same mixed policy at both scales; compare squared budgets without sqrt.
decisions = []
for k in (.125, .5, 2.):
    a=((k,2*k),(2*k,5*k))
    out=decompose(a)
    rec=out["reconstructed_matrix"]
    e2=sum((F(rec[i][j])-F(a[i][j]))**2 for i in range(2) for j in range(2))
    rel=2.**-55
    relative2=34*F(k)**2*F(rel)**2
    assert (relative2>F(u)**2)==(k==2.)
    observed=out["reconstruction_error_frobenius"]
    want = e2<=max(F(u)**2,relative2)
    decisions.append(want)
    assert (observed<=max(u,rel*math.sqrt(34)*k))==want
    print("mixed budget: scale",k,"residual",observed,"accepted",want)

assert decisions[0] and not decisions[-1]
