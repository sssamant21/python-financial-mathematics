"""Eigenvectors (1,1),(1,-1) give eigenvalues a+b and a-b exactly."""
import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_04 import classify
for a,b,below,at in [(2,1,"positive_definite","positive_semidefinite"),
                     (1,2,"indefinite","positive_semidefinite"),
                     (-2,1,"negative_definite","negative_semidefinite")]:
    for power in (-250,0,250):
        k=2.**power
        for tol,want in [(math.nextafter(1.,0.)*k,below),(k,at),(3*k,"numerically_zero")]:
            r=classify(((a*k,b*k),(b*k,a*k)),tol)
            assert sorted(r["eigenvalues"])==sorted(((a+b)*k,(a-b)*k))
            assert r["classification"]==want,(a,b,k,tol,r)
print("27 scaled non-diagonal cases matched analytic spectra and absolute-band labels")
