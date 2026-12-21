"""Independent selected Chapter 4 contract checks on extracted exact source."""
import copy
from datetime import date, datetime
from decimal import Decimal
import importlib.util
from itertools import permutations
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
def load(n):
    folder = next(root.glob(f'4.{n:02d}-*'))
    name = 'portfolio_holdings_manager' if n == 13 else 'chapter04_solutions' if n == 14 else 'reference'
    spec = importlib.util.spec_from_file_location(f'chapter4_{n}', folder / (name+'.py'))
    mod = importlib.util.module_from_spec(spec)
    if n == 13:
        sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod
m = {n:load(n) for n in range(1,15)}
results = []
def check(label, fn, expected):
    try:
        actual = fn()
        ok = actual == expected
    except Exception as exc:
        actual = f'{type(exc).__name__}: {exc}'
        ok = False
    results.append(ok)
    print(label, 'PASS' if ok else f'FAIL actual={actual!r} expected={expected!r}')
def reject(label, fn, expected=TypeError):
    try:
        got = fn()
        actual = 'accepted: '+repr(got)
    except Exception as exc:
        actual = type(exc).__name__
    results.append(actual == expected.__name__)
    print(label, 'PASS' if results[-1] else f'FAIL actual={actual} expected={expected.__name__}')

D = Decimal
class TagText(str):
    pass
class TagAmount(Decimal):
    pass
class TagInt(int):
    pass
class FalseFinite(Decimal):
    def is_finite(self):
        return True
    def __lt__(self, other):
        return False
    def __gt__(self, other):
        return True

tag = TagText('A'); tag.audit = []
money = TagAmount('2'); money.audit = []
period = TagInt(1); period.audit = []
# True source examples: each value is accepted by isinstance but shares mutable state.
# Also verify an overridden Decimal finiteness/comparison cannot falsify the financial domain.
payment = dict(payment_id='A', amount=D('2'), currency='USD', payment_date=date(2032,2,29), perspective='investor')
compact = {k:payment[k] for k in ('payment_id','amount','currency')}
positions = [{'instrument_id':'A','quantity':D('2')}]
ranked = [{'position_id':'A','currency':'USD','market_value':D('2')}]
event = {'event_id':'A','payment_date':date(2032,2,29),'amount':D('2')}
schedule = {'schedule_id':'S','currency':'USD','perspective':'investor','events':[event]}
cat = [{'security_id':'A','name':'Asset','quote_currency':'USD'}]
portfolio = {'portfolio_id':'P','snapshot_id':'S','holdings':[{'security_id':'A','quantity':D('2')}]}
def replace(d,k,v): return {**d,k:v}
def rowreplace(rows,k,v): return [replace(rows[0],k,v)]
def rank(rows=ranked, currency='USD', minimum=D('0'), limit=3):
    return m[8].ranked_positions(rows,currency=currency,minimum=minimum,limit=limit)
for k,v in [('payment_id',tag),('amount',money),('currency',TagText('USD')),('perspective',TagText('investor'))]:
    reject('4.1 scalar '+k,lambda k=k,v=v:m[1].validate_payment(replace(payment,k,v)))
reject('4.1 false finite',lambda:m[1].validate_payment(replace(payment,'amount',FalseFinite('NaN'))))
reject('4.2 amount',lambda:m[2].positive_cash_flows([money]))
reject('4.2 false finite',lambda:m[2].positive_cash_flows([FalseFinite('NaN')]))
reject('4.3 integer subclass',lambda:m[3].positive_period_flows([(period,D('1'))]))
reject('4.3 amount subclass',lambda:m[3].positive_period_flows([(1,money)]))
for k,v in [('payment_id',tag),('amount',money),('currency',TagText('USD'))]:
    reject('4.4 scalar '+k,lambda k=k,v=v:m[4].index_payments([replace(compact,k,v)]))
reject('4.5 identifier',lambda:m[5].reconcile_ids([tag],['A']))
for k,v in [('portfolio_id',TagText('P')),('currency',TagText('USD'))]:
    reject('4.6 scalar '+k,lambda k=k,v=v:m[6].flatten_portfolio(replace({'portfolio_id':'P','currency':'USD','positions':positions},k,v)))
for k,v in [('instrument_id',tag),('quantity',money),('quantity override negative',FalseFinite('-1'))]:
    key=k.split()[0]
    reject('4.6 position '+k,lambda key=key,v=v:m[6].flatten_portfolio({'portfolio_id':'P','currency':'USD','positions':rowreplace(positions,key,v)}))
for k,v in [('instrument_id',tag),('quantity',money),('quantity override negative',FalseFinite('-1'))]:
    key=k.split()[0]
    reject('4.7 position '+k,lambda key=key,v=v:m[7].build_active_views(rowreplace(positions,key,v)))
for k,v in [('position_id',tag),('currency',TagText('USD')),('market_value',money),('market_value override negative',FalseFinite('-1'))]:
    key=k.split()[0]
    reject('4.8 position '+k,lambda key=key,v=v:rank(rowreplace(ranked,key,v)))
reject('4.8 currency input',lambda:rank(currency=TagText('USD')))
reject('4.8 minimum input',lambda:rank(minimum=money))
reject('4.8 limit input',lambda:rank(limit=period))
for k,v in [('schedule_id',TagText('S')),('currency',TagText('USD')),('perspective',TagText('investor'))]:
    reject('4.9 schedule '+k,lambda k=k,v=v:m[9].normalize_schedule(replace(schedule,k,v)))
for k,v in [('event_id',tag),('amount',money),('amount false finite',FalseFinite('NaN'))]:
    key=k.split()[0]
    reject('4.9 event '+k,lambda key=key,v=v:m[9].normalize_schedule(replace(schedule,'events',[replace(event,key,v)])))
for k,v in [('security_id',tag),('name',TagText('Asset')),('quote_currency',TagText('USD'))]:
    reject('4.10 catalog '+k,lambda k=k,v=v:m[10].enrich_portfolio(rowreplace(cat,k,v),portfolio))
for k,v in [('portfolio_id',TagText('P')),('snapshot_id',TagText('S'))]:
    reject('4.10 wrapper '+k,lambda k=k,v=v:m[10].enrich_portfolio(cat,replace(portfolio,k,v)))
for k,v in [('security_id',tag),('quantity',money),('quantity override negative',FalseFinite('-1'))]:
    key=k.split()[0]
    reject('4.10 holding '+k,lambda key=key,v=v:m[10].enrich_portfolio(cat,replace(portfolio,'holdings',rowreplace(portfolio['holdings'],key,v))))
def payment_scalar_isolated():
    tagged=TagText('P'); tagged.audit=[]
    try:
        result=m[1].validate_payment(replace(payment,'payment_id',tagged))
    except TypeError:
        return True
    result['payment_id'].audit.append('edited through returned record')
    return tagged.audit == []
check('4.1 returned scalar mutable-state isolation',payment_scalar_isolated,True)
# Already strict later references: controls against inadvertent policy divergence.
for n,fn in [(11,m[11].capture_holdings),(12,m[12].build_views),(14,m[14].capture)]:
    reject(f'{n} existing exact scalar control',lambda fn=fn:fn([{'security_id':'A','quantity':money}]))
reject('4.13 existing exact scalar control',lambda:m[13].holdings_report(cat,replace(portfolio,'holdings',rowreplace(portfolio['holdings'],'quantity',money))))
# Independently derived small, deterministic financial/identity expectations.
for n in (-2,0,1,7):
    a=D(n); values=[D('3'),a,D('-1'),D('3'),D('0')]
    expected=[D('3')]+([a] if n>0 else [])+[D('3')]
    check(f'list selection {n}',lambda:m[2].positive_cash_flows(values),expected)
    expected_pairs=[(9,D('3'))]+([(1,a)] if n>0 else [])+[(2,D('3'))]
    check(f'tuple selection {n}',lambda:m[3].positive_period_flows(list(zip([9,1,0,2,5],values))),expected_pairs)
for amount in (D('-20'),D('-0'),D('0.0001')):
    p=replace(payment,'amount',amount)
    check(f'signed payment {amount}',lambda:m[1].validate_payment(p),p)
    check(f'payment index {amount}',lambda:m[4].index_payments([replace(compact,'amount',amount)]),{'A':replace(compact,'amount',amount)})
check('membership duplicates',lambda:m[5].reconcile_ids(['A','B','C'],['B','B','D','D']),{'missing':{'A','C'},'unexpected':{'D'},'matched':{'B'},'duplicate_received':{'B','D'}})
check('flatten units',lambda:m[6].flatten_portfolio({'portfolio_id':'P','currency':'EUR','positions':positions}),[{'portfolio_id':'P','currency':'EUR','instrument_id':'A','quantity':D('2')}])
check('active views',lambda:m[7].build_active_views([{'instrument_id':'B','quantity':D('0')},*positions]),(positions,{'A':D('2')}))
r=[{'position_id':sid,'currency':ccy,'market_value':D(val)} for sid,ccy,val in [('B','USD',2),('A','USD',2),('D','EUR',100),('C','USD',1)]]
for idx,perm in enumerate(permutations(r)):
    check(f'ranking permutation {idx}',lambda perm=perm:rank(list(perm),minimum=D('2'),limit=2),[r[1],r[0]])
reject('validate excluded rows even with limit zero',lambda:rank([*r,{'position_id':'Z','currency':'EUR','market_value':D('-1')}],limit=0),ValueError)
e0={'event_id':'Z','payment_date':date(2031,1,1),'amount':D('-5')}
e1={'event_id':'B','payment_date':date(2032,2,29),'amount':D('0')}
e2={'event_id':'A','payment_date':date(2032,2,29),'amount':D('7.125')}
for idx,perm in enumerate(permutations([e0,e1,e2])):
    s=replace(schedule,'events',list(perm))
    check(f'schedule permutation {idx}',lambda s=s:m[9].normalize_schedule(s),(replace(s,'events',[e0,e2,e1]),{e0['payment_date']:[e0],e1['payment_date']:[e2,e1]}))
reject('datetime not date',lambda:m[9].normalize_schedule(replace(schedule,'events',[replace(event,'payment_date',datetime(2032,2,29))])))
check('enriched portfolio',lambda:m[10].enrich_portfolio(cat,portfolio),{'portfolio_id':'P','snapshot_id':'S','holdings':[{'portfolio_id':'P','snapshot_id':'S','security_id':'A','name':'Asset','quote_currency':'USD','quantity':D('2')}]})
base=m[13].sample_portfolio(); catalog=m[13].sample_catalog()
base_copy=copy.deepcopy(base)
s1=m[13].apply_command(catalog,base,operation='add',security_id='SEC-C',quantity=D('3'),next_snapshot_id='S1')
s2=m[13].apply_command(catalog,s1,operation='replace',security_id='SEC-A',quantity=D('20'),next_snapshot_id='S2')
s3=m[13].apply_command(catalog,s2,operation='remove',security_id='SEC-B',next_snapshot_id='S3')
holdings=[{'security_id':'SEC-A','quantity':D('20')},{'security_id':'SEC-C','quantity':D('3')}]
check('project exact command chain',lambda:s3,{'portfolio_id':'PORT-01','snapshot_id':'S3','holdings':holdings})
check('baseline preservation',lambda:base,base_copy)
check('companion snapshot',lambda:m[14].capture(holdings),(('SEC-A',D('20')),('SEC-C',D('3'))))
check('ordered snapshot',lambda:m[11].capture_holdings(holdings),(('SEC-A',D('20')),('SEC-C',D('3'))))
check('independent views',lambda:m[12].build_views(holdings),((('SEC-A',D('20')),('SEC-C',D('3'))),{'SEC-A':D('20'),'SEC-C':D('3')},frozenset({'SEC-A','SEC-C'})))
check('companion threshold',lambda:m[14].at_least(holdings,D('20')),[holdings[0]])
check('companion grouped events',lambda:m[14].group_events([e1,e0,e2]),{e0['payment_date']:[e0],e1['payment_date']:[e2,e1]})
print('TOTAL',sum(results),'PASS',len(results)-sum(results),'FAIL')
sys.exit(not all(results))
