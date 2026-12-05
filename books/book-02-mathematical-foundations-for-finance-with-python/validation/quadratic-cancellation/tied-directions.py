"""Compare the helper tie-break with a rotated optimal rank-one projection."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_07 import low_rank_diagonal_exposure
x=low_rank_diagonal_exposure(2,2,1)
assert x["approximation"]==((2,0),(0,0),(0,0))
# 2*u*u^T for u=(1,1)/sqrt(2) gives four ones, unlike the helper.
# Each residual is rank one, so its spectral and Frobenius norms coincide.
for a in (x["approximation"],((1,1),(1,1),(0,0))):
    assert a[0][0]*a[1][1]==a[0][1]*a[1][0]
    r=[[v-w for v,w in zip(row,other)] for row,other in zip(x["original"],a)]
    assert r[0][0]*r[1][1]==r[0][1]*r[1][0]
    assert sum(v*v for row in r for v in row)==4
    assert sum(v*v for row in a for v in row)==4
assert x["spectral_error"]==x["frobenius_error"]==2
assert x["retained_squared_energy_fraction"]==0.5
print("coordinate and rotated solutions: rank one, both errors 2, squared energy 4/8")

# Signed loss = original exposure minus approximated exposure.
for w,coordinate,rotated in [((1,0),(0,0,0),(1,-1,0)),
                             ((1,1),(0,2,0),(0,0,0)),
                             ((1,-1),(0,-2,0),(2,-2,0))]:
    for a,want in [(x["approximation"],coordinate),(((1,1),(1,1),(0,0)),rotated)]:
        loss=tuple(sum((orig-kept)*position for orig,kept,position in zip(row,approx,w))
                   for row,approx in zip(x["original"],a))
        assert loss==want
        assert sum(v*v for v in loss)<=4*sum(v*v for v in w)
    print("positions",w,"coordinate loss",coordinate,"rotated loss",rotated)

# Three adjacent binary64 values: optimal error equals the smaller magnitude,
# although the selected matrix jumps from one coordinate axis to the other.
import math
for b,axis,error in [(math.nextafter(2.,0.),0,math.nextafter(2.,0.)),
                     (2.,0,2.),(math.nextafter(2.,3.),1,2.)]:
    out=low_rank_diagonal_exposure(2,b,1)
    want=((2,0),(0,0),(0,0)) if axis==0 else ((0,0),(0,b),(0,0))
    assert out["approximation"]==want and out["actual_rank"]==1
    assert out["frobenius_error"]==out["spectral_error"]==error
    print("second magnitude",repr(b),"retained axis",axis,"optimal error",repr(error))

# For diag(2,b), retained / total squared energy = max(4,b²)/(4+b²).
# Evaluate exactly before converting once to the nearest binary64 reference.
from fractions import Fraction
for b in (math.nextafter(2.,0.),2.,math.nextafter(2.,3.)):
    squared=Fraction(b)**2
    oracle=max(4,squared)/(4+squared)
    nearest=float(oracle)
    observed=low_rank_diagonal_exposure(2,b,1)["retained_squared_energy_fraction"]
    assert (oracle==Fraction(1,2))==(b==2)
    assert abs(observed-nearest)<=math.ulp(nearest)
    print("b",repr(b),"exact",str(oracle),"nearest",repr(nearest),"reported",repr(observed))
