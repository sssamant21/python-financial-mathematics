"""Check term-by-term changes to exact KKT certificates at a binding cap."""
import runpy,math
from pathlib import Path
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
# x=y=u=1/2: gradients .05,.10 => lambda=-.10, cap multiplier=.05.
for label,lam,m,stat,comp,ok in [
    ('control',-.10,(0,0,.05),(0,0),(0,0,0),True),
    ('wrong equality price',-.09,(0,0,.05),(.01,.01),(0,0,0),False),
    ('wrong cap price',-.10,(0,0,-.05),(-.10,0),(0,0,0),False),
    ('balanced stationarity but noncomplementary',-.10,(.125,0,.175),(0,0),(-.0625,0,0),False)]:
    r=f((.5,.5),lam,m,.5)
    assert r['passes'] is ok
    assert all(math.isclose(a,b,abs_tol=1e-15) for a,b in zip((*r['stationarity'],*r['complementarity']),(*stat,*comp),strict=True))
    print(label,r['passes'],r['stationarity'],r['complementarity'])
