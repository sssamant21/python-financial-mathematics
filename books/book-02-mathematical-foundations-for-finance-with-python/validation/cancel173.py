from pathlib import Path
import sys,runpy
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
for z in (sys.float_info.max,-sys.float_info.max):
    # Zero weights and zero cap: all products vanish; z-(-z)+(-z)=z.
    r=f((0,0),z,(-z,0,-z),0)
    assert r['stationarity']==(z,z) and not r['passes']
    try: f((0,0),z,(-z,0,0),0)
    except ValueError as exc: assert 'stationarity' in str(exc)
    else: raise AssertionError('true overflow accepted')
print('Both signs: recovered finite residual z; rejected 2z.')
