from pathlib import Path
import runpy
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
u=float.fromhex('0x1p-1074')
for sign in (-1,1):
    # First product is -sign * 2^-1075, nonzero but unreportable.
    try: r=f((.5,.5),0,(sign*u,0,0),1,0)
    except ValueError as e: assert 'complementarity' in str(e)
    else: raise AssertionError(('nonzero reported as zero',r['complementarity']))
    assert f((.5,.5),0,(sign*2*u,0,0),1,0)['complementarity'][0]==-sign*u
assert f((0,1),0,(u,0,0),1,0)['complementarity'][0]==0
print('Both half-minimum products rejected; both representable neighbors and genuine zero preserved.')
