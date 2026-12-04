"""For diag(1,d) the eigenvalues are 1 and d; test inclusive zero band."""
import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_04 import classify
for tol in (0., 2**-20):
    for d,sign in [(0.,0), (tol,0),(-tol,0),
                   (math.nextafter(tol, math.inf),1),
                   (math.nextafter(-tol,-math.inf),-1),
                   (math.nextafter(tol,0.),0),(math.nextafter(-tol,0.),0)]:
        r=classify(((1,0),(0,d)),tol)
        assert sorted(r["eigenvalues"])==[d,1], (d,r)
        assert sorted(r["eigenvalue_signs"])==[sign,1]
        assert r["classification"]=={0:"positive_semidefinite",1:"positive_definite",-1:"indefinite"}[sign]
print("At zero and nonzero tolerance both signs classified correctly on and around the boundary")
