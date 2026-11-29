from fractions import Fraction as F
from pathlib import Path
import sys,math,financial_toolkit as m
assert Path(m.__file__).resolve().is_relative_to(Path(sys.prefix).resolve())
n=0
def ck(a,b):
    global n
    assert a==b,(a,b);n+=1
for initial,rate in [(100.,.1),(1e308,-.5),(100.,-1.),(5e-324,0.)]:
    ck(m.simulate_two_outcome(initial,rate,0.,1.,2,1).terminal_values,(float(F(initial)*(1+F(rate))),)*2)
for args in [(1e308,1.,0.,1e-10,2,1),(5e-324,-.75,0.,1.,2,1)]:
    try:m.simulate_two_outcome(*args)
    except ValueError:n+=1
    else:raise AssertionError(args)
ck(m.simulate_two_outcome(1e308,1.,0.,0.,2,1).terminal_values,(1e308,)*2)
r=m.simulate_two_outcome(100.,.1,-.1,.5,1000,42)
up=float(F(100.)*(1+F(.1)));down=float(F(100.)*(1+F(-.1)))
k=r.terminal_values.count(up);ck(k+r.terminal_values.count(down),1000);ck(k,480)
mean=(k*F(up)+(1000-k)*F(down))/1000
variance=F(k*(1000-k),1000*999)*(F(up)-F(down))**2
s=m.summarize_sample(r.terminal_values)
ck(s.count,1000);assert math.isclose(s.mean,float(mean),rel_tol=5e-14);n+=1
assert math.isclose(s.sample_variance,float(variance),rel_tol=5e-14);n+=1
print("PASS",n,"installed predicates; up/down",k,1000-k,"mean",s.mean,"variance",s.sample_variance)

for values in ([1e308,1e308],[-1e154,1e154,-1e154,1e154],[1e16,math.nextafter(1e16,math.inf)]):
    v=list(map(F,values));mean=sum(v)/len(v);var=sum((x-mean)**2 for x in v)/(len(v)-1)
    r=m.summarize_sample(values);ck(r.mean,float(mean));ck(r.sample_variance,float(var));ck(r.sample_stddev,math.sqrt(float(var)))
for values in ([0.,1e-200],[0.,5e-324],[-1e308,1e308]):
    try:m.summarize_sample(values)
    except ValueError:n+=1
    else:raise AssertionError(values)
print("PASS",n,"total installed predicates")

for weights,returns in [([.6,.4],[.1,-.05]),([.5,.5],[5e-324,5e-324]),([1.,1e-12],[.1,0.]),([.5,.5],[.1,-.1])]:
    ck(m.portfolio_return(weights,returns),float(sum(F(w)*F(r) for w,r in zip(weights,returns))))
for weights,returns in [([.25,.75],[5e-324,0.]),([.5,math.nextafter(.499999999999,0.)],[.1,.1])]:
    try:m.portfolio_return(weights,returns)
    except ValueError:n+=1
    else:raise AssertionError(weights)
print("PASS",n,"total installed predicates")

for flows,rate in [([-100.,60.,60.],.1),([1e308,1e308,-1e308],0.),([0.,1e308,-5e307],-.5),([1.,-1.1],.1)]:
    ck(m.net_present_value(flows,rate),float(sum(F(v)/(1+F(rate))**i for i,v in enumerate(flows))))
try:m.net_present_value([0.,5e-324],1.)
except ValueError:n+=1
else:raise AssertionError("underflow accepted")
print("PASS",n,"total installed predicates")

for nper in (2,10000):
    rate=.1 if nper==2 else 2**-53
    for fn,sign in ((m.future_value,1),(m.present_value,-1)):
        ck(fn(100.,rate,nper),float(F(100.)*(1+F(rate))**(sign*nper)))
for fn,rate in ((m.future_value,-.5),(m.present_value,1.)):
    try:fn(5e-324,rate,1)
    except ValueError:n+=1
    else:raise AssertionError("underflow accepted")
ck(m.present_value_one_period(110.,.1),float(F(110.)/(1+F(.1))))
print("PASS",n,"total installed predicates")

for principal,rate,terms in [(1000.,.1,2),(1e308,.5,1),(1000.,0.,10)]:
    ck(m.level_payment(principal,rate,terms),float(F(principal)/sum((1+F(rate))**-i for i in range(1,terms+1))))
for face,coupon,yield_rate,terms in [(1e308,1.,1.,1),(5e-324,.5,0.,1),(100.,.05,-.1,2),(100.,0.,.05,2)]:
    ck(m.fixed_coupon_bond_price(face,coupon,yield_rate,terms),float(sum(F(face)*F(coupon)/(1+F(yield_rate))**i for i in range(1,terms+1))+F(face)/(1+F(yield_rate))**terms))
for fn,args in [(m.level_payment,(5e-324,0.,2)),(m.fixed_coupon_bond_price,(5e-324,0.,1.,1))]:
    try:fn(*args)
    except ValueError:n+=1
    else:raise AssertionError("underflow accepted")
print("PASS",n,"total installed predicates")

for a,b in [(100.,110.),(1e16,math.nextafter(1e16,math.inf)),(100.,0.)]:
    ck(m.simple_price_return(a,b),float((F(b)-F(a))/F(a)))
for rs in ([.1,-.1],[2**-53],[1e308,1e10,-1.],[1e308,1e308]+[math.nextafter(-1.,0.)]*20):
    ck(m.linked_return(rs),float(math.prod(1+F(r) for r in rs)-1))
for fn,args in [(m.simple_price_return,(1e308,1e-308)),(m.linked_return,([math.nextafter(-1.,0.)]*2,)),(m.linked_return,([5e-324,-5e-324],))]:
    try:fn(*args)
    except ValueError:n+=1
    else:raise AssertionError("unreportable return accepted")
print("PASS",n,"total installed predicates")
