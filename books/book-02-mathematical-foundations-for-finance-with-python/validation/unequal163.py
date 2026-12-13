"""[[1,2],[2,4]] is vvᵀ with v=(1,2); adding tI shifts roots 5,0."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_03 import classify_hessian_2x2 as classify
u=2.**-1074
for t in range(-8,5):
    for a,c in ((1+t,4+t),(4+t,1+t)):
        for b in (2,-2):
            r=classify(a*u,b*u,c*u)
            assert r['eigenvalues']==((5+t)*u,t*u),(a,b,c,r)
print('52 shifted rank-one subnormal spectra passed')
