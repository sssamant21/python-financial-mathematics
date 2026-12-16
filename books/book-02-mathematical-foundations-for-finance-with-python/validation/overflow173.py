import sys,runpy,json
from pathlib import Path
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
M=sys.float_info.max
errors=[]
for w,l,m,field in [((M,M),0,(0,0,0),'equality'),((2,0),0,(M,0,0),'complementarity'),((0,1),M,(-M,0,0),'stationarity')]:
    try: r=f(w,l,m)
    except ValueError as e: assert field in str(e);print(field,'overflow rejected')
    else: errors.append(field);print(field,'returned:',r)
assert not errors,errors
# Large, finite signed inequality residuals remain reportable.
json.dumps(f((M,-M),0,(0,0,0)),allow_nan=False)
