"""Run from Book 1 on reviewed listings. Check linkage using terminal wealth."""
from decimal import Decimal as D, localcontext
from itertools import product
from pathlib import Path
import csv, math, types
import audit as a

def load(n):
    module = types.ModuleType(f'listing{n}')
    exec(a.code(21,n)[0],module.__dict__)
    return module

portfolio = load(10).portfolio_return
link = load(9).linked_return
rates = [-1.,math.nextafter(-1.,0.),-0.75,-0.125,0.,0.25,1.,3.]
rows = []
with localcontext() as ctx:
    ctx.prec = 180
    for k,x,y in product(range(9),rates,rates):
        w = k/8
        wealth = D(w)*(1+D(x))+D(1-w)*(1+D(y))
        reference = float(wealth-1)
        try:
            value = portfolio([w,1-w],[x,y])
        except ValueError:
            if not (wealth>0 and reference==-1):
                raise
            outcome = 'rejected false total loss'
        else:
            if value!=reference or (value==-1)!=(wealth==0):
                raise AssertionError((w,x,y,wealth,value))
            result = link([value,0.25])
            if result!=float((1+D(value))*D('1.25')-1):
                raise AssertionError((value,result))
            outcome = 'linked'
        rows.append((w,x,y,wealth,outcome))
with (a.q/'ch21_edges.csv').open('w',newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['weight_A','return_A','return_B','gross_wealth','outcome'])
    writer.writerows(rows)
print(len(rows),sum(row[-1]=='linked' for row in rows))
