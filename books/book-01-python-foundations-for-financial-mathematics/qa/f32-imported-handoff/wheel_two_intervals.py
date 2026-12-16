"""Supplemental exercise executed inside the installed-wheel consumer."""
from fractions import Fraction as Q
import json
from pipeline import example,run_pipeline
from financial_toolkit import linked_return
a,b=json.loads(example())
c=dict(b,close=a['close'],observation_date='2026-01-07',available_at='2026-01-07T22:00:00Z')
rates=[]
for left,right in ((a,b),(b,c)):
    payload,_=run_pipeline(json.dumps([left,right]).encode(),right['available_at'])
    value=Q(json.loads(payload)['simple_return'])
    exact=Q(right['close'])/Q(left['close'])-1
    assert float(value)==float(exact)
    rates.append(float(value))
result=linked_return(rates)
assert result==float((1+Q(rates[0]))*(1+Q(rates[1]))-1)
assert Q(c['close'])/Q(a['close'])-1==0 and 0<abs(result)<1e-17
print('100 -> 101.50 -> 100: exact endpoint 0; linked represented returns',result)
