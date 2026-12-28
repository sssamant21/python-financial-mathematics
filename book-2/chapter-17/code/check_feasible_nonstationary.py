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

# For u below 8/11 the optimum sits at u and excess variance is
# (11/100)*(u-8/11)^2. Compare differences without assuming exact subtraction.
for u in (F(1,8), F(1,2), F(11,16)):
    s=optimal_portfolio(float(u))
    delta=F(11,100)*(u-xmin)**2
    assert s["weights"]==(float(u),float(1-u)) and s["exact_model_regime"]=="binding"
    measured=F.from_float(s["variance"])-floor
    assert measured>0 and abs(measured-delta)<=2*ulp(float(floor+delta))
    assert kkt_report(s)["passes"]
    print("cap",u,"excess",delta)

from section_17_04 import shadow_price,value_function
u=F(1,2)
mu=F(1,20)
assert shadow_price(float(u))==float(mu)
for h in (F(1,16),F(1,8),F(1,4)):
    # After reaching xmin, any additional relaxation has zero value.
    d=min(h,xmin-u)
    gain=mu*d-F(11,100)*d*d
    actual=value_function(float(u))-value_function(float(u+h))
    assert abs(F(actual)-gain)<=3*ulp(value_function(float(u)))
    assert 0<actual<float(mu*h)
    print("relaxation",h,"exact benefit",gain)

# Tighten from an inactive cap: only the portion below 8/11 increases variance.
start=F(7,8)
assert shadow_price(float(start))==0
for end in (F(3,4), F(11,16), F(1,2)):
    distance=max(F(0),xmin-end)
    cost=F(11,100)*distance**2
    observed=value_function(float(end))-value_function(float(start))
    assert abs(F(observed)-cost)<=3*ulp(value_function(float(end)))
    assert (observed>0)==(end<xmin)
    assert shadow_price(float(end))==float(F(22,100)*distance)
    print('tightened to',end,'variance cost',cost)

# Endpoint model V(h)=9/100-4h/25+11h²/100 for small positive caps.
assert shadow_price(0)==float(F(4,25))
for h in (F(1,16),F(1,64)):
    slope=(value_function(0)-value_function(float(h)))/float(h)
    assert abs(slope-float(F(4,25)-11*h/100))<=3*ulp(value_function(0))/float(h)
try: value_function(-1/64)
except ValueError: pass
else: raise AssertionError('negative cap accepted')
print('endpoint relaxation quotients verified; tightening below zero rejected')

endpoint=optimal_portfolio(0)
for shift in (F(0),F(1,4),F(1)):
    candidate=dict(endpoint,multipliers=(float(shift),0.,float(shift+F(4,25))))
    assert kkt_report(candidate)["passes"]
    assert (candidate["multipliers"][2]==shadow_price(0))==(shift==0)
print('three endpoint certificates pass at default tolerance; only unshifted cap multiplier matches sensitivity')
