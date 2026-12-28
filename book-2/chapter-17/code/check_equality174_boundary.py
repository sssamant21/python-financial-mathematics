import math
from section_17_04 import optimal_portfolio,kkt_report
s=optimal_portfolio(.5)
s["weights"]=(.5,math.nextafter(.5,1))
for tol in (2**-54,2**-53):
    r=kkt_report(s,tol)
    print(r["equality_residual"],r["passes"])
    assert r["equality_residual"]==2**-53 and r["passes"]==(tol>=2**-53)
