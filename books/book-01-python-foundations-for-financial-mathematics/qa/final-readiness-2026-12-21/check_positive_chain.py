"""Verify positive-price conversion in the actual retained supplemental F32 chain.
Run from the book; no real provider or live system. Expected returns are derived
from exact price ratios; the source consumer is observed, not replaced by an oracle.
"""
import importlib.util
import json
import sys
from fractions import Fraction
from pathlib import Path

runner=Path(__file__).resolve().parents[1]/'f32-provenance-chain-2026-12-21/check_chain.py'
spec=importlib.util.spec_from_file_location('chain',runner)
chain=importlib.util.module_from_spec(spec);spec.loader.exec_module(chain)
actual_consumer=chain.consumer['linked_return'];calls=[]
def observed(rates):
    calls.append(tuple(rates));return actual_consumer(rates)
chain.consumer['linked_return']=observed

def pair(a,b):
    return chain.pair(dict(chain.rows[0],close=a),dict(chain.rows[1],close=b))

cases=[('binary64 rounds to total loss','1','1e-17',True),
       ('published decimal rounds to total loss','1e100','1e-100',True),
       ('negative but reportable','1','1e-15',False),
       ('flat strictly positive','100','100',False),
       ('ordinary increase','100','125',False),
       ('ordinary decrease','125','109.375',False)]
failed=0
for name,a,b,reject in cases:
    raw=pair(a,b);expected=Fraction(b)/Fraction(a)-1;report=json.loads(chain.build(raw,chain.meta,chain.cutoff)[1])['simple_return'];calls.clear()
    try:actual=chain.chain([(raw,chain.meta)])[1]
    except ValueError as exc:
        actual=str(exc);passed=reject and not calls
    else:passed=not reject and actual==float(expected) and len(calls)==1
    failed+=not passed;print('PASS' if passed else 'FAIL',name,'exact=',str(expected),'report=',report,'actual=',actual,'consumer calls=',len(calls))
# Reject the entire chain before the consumer, including when an eligible prefix exists.
r0,r1,r2=chain.rows
first=chain.pair(r0,dict(r1,close='125'))
last=chain.pair(dict(r1,close='125'),dict(r2,close='1e-20'))
calls.clear()
try:actual=chain.chain([(first,chain.meta),(last,chain.meta)])[1]
except ValueError as exc:actual=str(exc);passed=not calls
else:passed=False
failed+=not passed;print('PASS' if passed else 'FAIL','eligible prefix then nonreportable loss',actual,'consumer calls=',len(calls))
print('TOTAL',7-failed,'/ 7 passed');sys.exit(bool(failed))
