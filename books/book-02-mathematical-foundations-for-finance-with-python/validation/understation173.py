import runpy
from pathlib import Path
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
u=float.fromhex('0x1p-1074')
for sign in (-1,1):
    # y=0: gradients are 4x/50 and x/50.
    try: r=f((sign*u,0),0,(0,0,0),1,0)
    except ValueError as e: assert 'stationarity residual underflow' in str(e)
    else: raise AssertionError(('lost nonzero components',r['stationarity']))
    assert f((sign*50*u,0),0,(0,0,0),1,0)['stationarity']==(sign*4*u,sign*u)
assert f((0,0),0,(0,0,0),1,0)['stationarity']==(0,0)
print('Signed nonzero-to-zero rejected; representable subnormals and genuine zeros retained.')
