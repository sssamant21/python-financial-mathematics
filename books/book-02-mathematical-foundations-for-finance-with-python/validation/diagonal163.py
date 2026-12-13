"""The coordinate vectors are eigenvectors of every diagonal Hessian."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_03 import classify_hessian_2x2 as classify
u=2.**-60
for a,c,kind in [(1,u,'positive definite'),(-1,-u,'negative definite'),(1,-u,'indefinite'),(-1,u,'indefinite')]:
    for x,y in ((a,c),(c,a)):
        r=classify(x,0,y)
        assert r['eigenvalues']==tuple(sorted((x,y),reverse=True)),(x,y,r)
        assert r['category']==kind and r['determinant']==x*y
assert classify(1,0,u,u)['category']=='positive semidefinite or numerically inconclusive'
print('Eight diagonal eigenpairs and a tolerance boundary passed')
