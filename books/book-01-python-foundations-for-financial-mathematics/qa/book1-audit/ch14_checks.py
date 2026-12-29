"""Independent numerical and finite-event checks. Run from Book 1."""
from fractions import Fraction as F
from itertools import product
import math, types
import mpmath as mp
import audit as a

def listing(i):
    mod = types.ModuleType(f"probability{i}")
    exec(max(a.code(14,i),key=len),mod.__dict__)
    return mod

conditional, events, normal, sampling, project, exercises = map(listing,(4,5,13,14,16,17))
count = 0
def compare(x,y):
    global count
    if not math.isclose(x,float(y),rel_tol=2e-14,abs_tol=0):
        raise ValueError((x,y))
    count += 1

weights = dict(enumerate([.1,.2,.3,.4]))
states = [0,1,1,2,2,2,3,3,3,3]
sets = [{j for j in weights if (1<<j)&mask} for mask in range(16)]
for left,right in product(sets,repeat=2):
    n = sum(s in left for s in states)
    d = sum(s in right for s in states)
    both = sum(s in left and s in right for s in states)
    compare(events.independent(weights,left,right),10*both==n*d)
    if d:
        compare(conditional.conditional(weights,left,right),F(both,d))
print(count,"finite event comparisons passed")
mp.mp.dps=360
for p in [1e-300,1e-100,1e-20,1e-6,.025,.249999,.25,.30,.49,.49999999,
          .499999999999,.4999999999999999,.49999999999999994,.5,.5000000000000001,
          .500000000001,.50000001,.51,.70,.75,.750001,.975,.9999999999999999]:
    z = mp.sqrt(2)*mp.erfinv(2*mp.mpf(str(p))-1)
    compare(normal.quantile(p),z)
    compare(normal.loss_var(0,.02,p,100000),z*2000)
print(count,"cumulative checks after inverse normal and loss quantiles")
for sample in [[-.1,.3],[-.3,.1],[0,0,1,2,5],[-10,3,10],[.01,.13,.22,.31]]:
    for j in range(101):
        i,remainder = divmod((len(sample)-1)*j,100)
        x = F(str(sample[i]))
        if remainder:
            x += (F(str(sample[i+1]))-x)*remainder/100
        for fn in (sampling.quantile,project.empirical_quantile,exercises.empirical_quantile):
            compare(fn(sample,j/100),x)
print(count,"total checks passed")
