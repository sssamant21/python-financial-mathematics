"""Supplemental local teaching handoff; no actual market-data authentication.

Only equal-weighted scenario observations, two-asset static nonnegative weights,
single-period simple returns and zero external flows/fees. Reconciliation is
exact for the supplied fixtures, not a universal rounding tolerance policy.
"""
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta
from fractions import Fraction as F
from pathlib import Path
import hashlib, math, re, sys

root = Path(__file__).resolve().parents[2]
def source(section, marker):
    p=next((root/'chapter-18').glob(section+'-*.md'))
    raw=p.read_bytes()
    code=next(c for _,c in re.findall(r'(?ms)^(`{3,}|~{3,})python[^\n]*\n(.*?)^\1[ \t]*$',raw.decode()) if marker in c)
    print(section, 'manuscript_sha256',hashlib.sha256(raw).hexdigest(),'listing_sha256',hashlib.sha256(code.encode()).hexdigest())
    ns={'__name__':'source_check'}
    exec(compile(code,str(p),'exec'),ns)
    return ns

sim=source('18.11','class PortfolioTests')
risk=source('18.12','class RiskTests')

@dataclass(frozen=True)
class Contract:
    position: str
    currency: str
    valuation_date: date
    horizon_date: date
    measure: str
    basis: str
    model: str
    initial: int|float
    weights: tuple
    paths: int
    external_cashflow: int|float
    fees: int|float

def q(x):
    if type(x) not in (int,float):
        raise ValueError('finite builtin number required')
    try:
        if not math.isfinite(x):
            raise ValueError('finite builtin number required')
    except OverflowError as e:
        raise ValueError('outside supported numeric range') from e
    return F(str(x)) if type(x) is float else F(x)

def checked(c):
    if type(c) is not Contract:
        raise ValueError('explicit teaching contract required')
    if type(c.position) is not str or not re.fullmatch(r'[A-Z0-9_-]{1,64}',c.position):
        raise ValueError('position identifier required')
    if type(c.currency) is not str or not re.fullmatch(r'[A-Z]{3}',c.currency):
        raise ValueError('three-letter currency label required')
    if type(c.valuation_date) is not date or type(c.horizon_date) is not date or c.horizon_date<=c.valuation_date:
        raise ValueError('explicit increasing dates required')
    if (type(c.measure) is not str or c.measure!='physical-scenario' or
        type(c.basis) is not str or c.basis!='simple-one-period' or
        type(c.model) is not str or c.model not in ('signed-normal','nonnegative-terminal')):
        raise ValueError('unsupported measure, basis or model')
    if q(c.initial)<=0 or q(c.external_cashflow)!=0 or q(c.fees)!=0:
        raise ValueError('positive initial and zero external flows and fees required')
    if type(c.weights) is not tuple or len(c.weights)!=2:
        raise ValueError('two explicit fixed weights required')
    w=tuple(map(q,c.weights))
    if min(w)<0 or sum(w)!=1:
        raise ValueError('nonnegative exact unit-sum weights required')
    if type(c.paths) is not int or not 2<=c.paths<=100000:
        raise ValueError('bounded path count required')
    return (c.position,c.currency,c.valuation_date,c.horizon_date,c.measure,c.basis,c.model,q(c.initial),w,c.paths)

def handoff(producer, consumer, rows):
    if checked(producer)!=checked(consumer):
        raise ValueError('producer and consumer model contracts disagree')
    if type(rows) not in (tuple,list) or len(rows)!=producer.paths:
        raise ValueError('ordered bounded row count mismatch')
    returns=[]
    w1,w2=map(q,producer.weights)
    for row in rows:
        if type(row) not in (tuple,list) or len(row)!=3:
            raise ValueError('three return fields required')
        r1,r2,rp=map(q,row)
        if w1*r1+w2*r2!=rp:
            raise ValueError('portfolio return does not reconcile exactly')
        if producer.model=='nonnegative-terminal' and min(r1,r2,rp)<-1:
            raise ValueError('nonnegative-terminal model violation')
        returns.append(row[2])
    return risk['losses_from_returns'](producer.initial,returns,allow_signed_model=producer.model=='signed-normal')

def make(model='signed-normal', paths=4):
    return Contract('SYNTHETIC-AB','USD',date(2025,1,2),date(2025,2,2),
                    'physical-scenario','simple-one-period',model,100,(.5,.5),paths,0,0)

passed=failed=0
def check(label,fn):
    global passed,failed
    try:
        if not fn():raise AssertionError('predicate false')
    except Exception as e:
        failed+=1;print('FAIL',label,repr(e))
    else:
        passed+=1;print('PASS',label)

def rejection(label,fn):
    def reject():
        try:fn()
        except ValueError:return True
        return False
    check(label,reject)

c=make()
rows=[(-1.2,-1.4,-1.3),(-1e-18,-1e-18,-1e-18),(.2,.4,.3),(0,0,0)]
expected=[130,1e-16,-30,0]
check('signed handoff exact ordered losses',lambda:handoff(c,c,rows)==expected)
check('source summary loss frequency',lambda:risk['loss_frequency'](handoff(c,c,rows))==sim['summarize'](rows,100)['loss_frequency']==.5)
check('source VaR75, ES75',lambda:risk['nearest_rank_var'](handoff(c,c,rows),.75)==1e-16 and risk['empirical_es'](handoff(c,c,rows),.75)==130)
check('equal metadata copies',lambda:handoff(c,replace(c,initial=100.,weights=(.5,.5)),rows)==expected)
ordinary=make('nonnegative-terminal')
nonnegative=[(-1,-1,-1),(-.2,0,-.1),(.2,.4,.3),(0,0,0)]
check('ordinary model and zero terminal',lambda:handoff(ordinary,ordinary,nonnegative)==[100,10,-30,0])
rejection('ordinary model rejects signed paths',lambda:handoff(ordinary,ordinary,rows))
for field,value in [('position','SYNTHETIC-CD'),('currency','EUR'),('valuation_date',date(2025,1,3)),('horizon_date',date(2025,2,3)),('model','nonnegative-terminal'),('initial',101),('weights',(.25,.75)),('paths',5)]:
    rejection('valid but mismatched '+field,lambda:handoff(c,replace(c,**{field:value}),rows))
for field,value in [('position','x'),('currency','usd'),('valuation_date',datetime(2025,1,2)),('horizon_date',c.valuation_date),('measure','risk-neutral'),('basis','log'),('model','unknown'),('initial',True),('initial',float('inf')),('weights',(.5,.49)),('weights',(True,0)),('weights',(.5,.5,0)),('paths',True),('paths',100001),('external_cashflow',1),('fees',.01),('fees',False)]:
    rejection('invalid shared '+field+' '+str(value),lambda:handoff(replace(c,**{field:value}),replace(c,**{field:value}),rows))
for label,bad in [('short',rows[:-1]),('long',rows+[rows[0]]),('mapping',{i:r for i,r in enumerate(rows)}),('unordered',set(rows)),('generator',iter(rows)),('bad tuple',[(-1.2,-1.4,-1.2)]+rows[1:]),('malformed',[(-1.2,-1.4)]+rows[1:]),('nan',[(-1.2,-1.4,float('nan'))]+rows[1:]),('bool',[(True,0,.5)]+rows[1:])]:
    rejection('invalid rows '+label,lambda:handoff(c,c,bad))

class Untouchable:
    def __iter__(self):raise AssertionError('must reject mismatch before rows')
    def __len__(self):raise AssertionError('must reject mismatch before rows')
rejection('metadata mismatch precedes row consumption',lambda:handoff(c,replace(c,currency='EUR'),Untouchable()))

# Perfect-correlation equal-parameter source case, where component and
# portfolio return equality is exact even after reporting.
c2=make(paths=128)
actual=sim['simulate'](128,42,0,0,2,2,1,.5,.5)
expected2=[-F(str(rp))*100 for _,_,rp in actual]
losses=handoff(c2,c2,actual)
check('actual source simulation full path count and order',lambda:len(losses)==len(expected2) and all(math.isclose(a,float(b),rel_tol=2e-15,abs_tol=0) for a,b in zip(losses,expected2)))
check('actual source negative terminals preserved',lambda:max(losses)>100 and any(rp<-1 for _,_,rp in actual))
check('actual source loss frequency',lambda:risk['loss_frequency'](losses)==sim['summarize'](actual,100)['loss_frequency'])
print('SUMMARY',passed,failed)
sys.exit(bool(failed))
