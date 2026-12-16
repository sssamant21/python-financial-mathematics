from fractions import Fraction
from pathlib import Path
import runpy, math
m=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_01.py'))
for b in (math.nextafter(.5,0),.5,math.nextafter(.5,1)):
    delta=Fraction(.5)+Fraction(b)-1
    report=m['feasibility'](.5,b,tolerance=0)
    assert report['equality_residual']==delta,(report,delta)
    assert report['feasible']==(delta==0)
    try: result=m['minimum_variance_full_investment'](.5,b)
    except ValueError as exc: assert delta<0 and str(exc)=='infeasible full-investment caps'
    else:
        assert delta>=0 and result['w1']==result['w2']==.5
    print(b,delta,'caps admit full investment:',delta>=0)
