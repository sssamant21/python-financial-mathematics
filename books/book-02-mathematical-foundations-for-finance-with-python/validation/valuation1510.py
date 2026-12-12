"""Fixed principal: expand the exponent along the rate/time shock path."""
from decimal import Decimal as D,localcontext
from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_07 as tay,section_15_08 as iso,section_15_09 as project
with localcontext() as ctx:
    ctx.prec=60
    r,t,dr,dt=map(D,('.05','2','.01','.5'))
    v=1000*(r*t).exp()
    a,b=t*dr+r*dt,dr*dt
    exact=1000*((r+dr)*(t+dt)).exp()-v
    linear,correction=v*a,v*(b+a*a/2)
    assert a==D('.045') and correction/v==D('.0060125')
    data=tay.assessment()['future_value']
    def check(got,want): assert math.isclose(got,float(want),rel_tol=3e-14),(got,want)
    for key,want in [('base',v),('exact_change',exact),('first_order_change',linear),
                     ('quadratic_correction',correction),('second_order_change',linear+correction),
                     ('second_order_error',linear+correction-exact)]:
        check(data[key],want)
    J=project.jacobian(1000,.05,2)
    for row,s,k in zip(J,(1,-1),(D(1),D('.5'))):
        f=k*(s*r*t).exp()
        for got,want in zip(row,(f,s*1000*t*f,s*1000*r*f)): check(got,want)
    check(project.hessians(1000,.05,2)[0][1][2],v*(1+r*t))
    check(iso.iso_value_slope(.05,2),-t/r)
    check(iso.exact_unchanged_value_time(.05,2,.001),r*t/(r+D('.001')))
print('Valuation gradients, mixed partial, shock corrections, signed error and maturity agree')
