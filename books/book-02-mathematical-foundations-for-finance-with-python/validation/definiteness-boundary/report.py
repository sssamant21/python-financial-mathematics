"""Compare raw spectral report with tolerance-aware classification, not just each other."""
import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_02 import decompose
from section_14_04 import classify
matrix=((1,2),(2,1))
# (1,1) and (1,-1) give the exact roots 3 and -1.
report=decompose(matrix)
assert report["eigenvalues"]==(3,-1) and report["determinant"]==-3 and report["trace"]==2
for tol, signs, label in [(0,(1,-1),"indefinite"),(math.nextafter(1.,0.),(1,-1),"indefinite"),
                          (1,(1,0),"positive_semidefinite"),(3,(0,0),"numerically_zero")]:
    result=classify(matrix,tol)
    assert result["eigenvalue_signs"]==signs and result["classification"]==label
    assert result["absolute_eigenvalue_tolerance"]==tol
    for key in ("eigenvalues","determinant","trace"):
        assert result[key]==report[key]
for i in range(2):
    for j in range(2):
        assert abs(report["reconstructed_matrix"][i][j]-matrix[i][j])<2e-15
print("Four tolerance labels verified; neither report discarded the negative eigenvalue")
