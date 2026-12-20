from section_17_04 import kkt_report
from fractions import Fraction as F

# Along (1/2+t,1/2-t), the variance change is -t/20 + 11*t*t/100.
t=F(1,16)
assert -t/20 + 11*t*t/100 < 0
s=dict(weights=(.5,.5),cap=1.,multipliers=(0.,0.,0.))
s["lambda"]=0.
r=kkt_report(s)
assert r["equality_residual"]==0 and r["inequalities"]==(-.5,-.5,-.5)
assert r["complementarity"]==(0,0,0) and not r["active"]
assert r["stationarity"]==(float(F(1,20)),float(F(1,10))) and not r["passes"]
print("feasible, complementary, nonstationary; feasible descent step verified")

from math import ulp
from section_17_04 import variance
# Independently expand around equal weights, checking descent and reverse direction.
for step in (t, -t, F(0)):
    expected=F(3,80)-step/20+11*step**2/100
    observed=variance(float(F(1,2)+step),float(F(1,2)-step))
    assert abs(observed-float(expected)) <= 2*ulp(float(expected))
    print(step, expected, observed)
assert variance(9/16,7/16)<variance(.5,.5)<variance(7/16,9/16)

from section_17_04 import optimal_portfolio
# Complete the square: V(x,1-x) = (11/100)(x-8/11)^2 + 7/220.
xmin, floor = F(8,11), F(7,220)
for cap in (1., .875, .75):
    sol=optimal_portfolio(cap)
    assert sol["weights"]==(float(xmin),float(1-xmin))
    assert sol["exact_model_regime"]=="inactive"
    assert abs(sol["variance"]-float(floor))<=2*ulp(float(floor))
    assert kkt_report(sol)["passes"]
print("three inactive caps match weights 8/11,3/11 and variance 7/220")
