from math import ulp
from section_17_05 import certificate, dual_report

tiny=ulp(0.)
failures=[]
for label,run in (
    ('dual objective',lambda b:dual_report(.5,0.,b,0.)['dual_objective']),
    # 4 + b/2 minus primal value 4 isolates the gap from objective underflow.
    ('duality gap',lambda b:certificate(0.,1.,.5,4.,b,1.)['duality_gap']),
):
    for units in (0,2,-2,1,-1):
        try: value=run(units*tiny)
        except ValueError as exc:
            assert abs(units)==1 and str(exc)==label+' underflow'
        else:
            if abs(units)==1: failures.append((label,units,value))
            else: assert value==(units//2)*tiny
assert not failures, failures
print('signed objective and gap underflow rejected; zero and signed minimum retained')
