"""Equal diagonal entries give eigenvectors (1,1) and (1,-1)."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_03 import classify_hessian_2x2 as classify
u=2.**-1074
for scale in (u,1.0):
    for sign in (1,-1):
        a=3*scale*sign
        roots=(a+scale,a-scale)
        for tolerance in (0.,2*scale):
            r=classify(a,scale,a,tolerance)
            assert r['eigenvalues']==roots,(roots,r)
            prefix='positive' if sign==1 else 'negative'
            assert r['category']==prefix+(' definite' if not tolerance else ' semidefinite or numerically inconclusive')
print('Eight signed spectra and tolerance classifications passed')
