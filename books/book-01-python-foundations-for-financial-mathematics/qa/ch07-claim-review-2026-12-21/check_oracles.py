"""Scoped independent arithmetic and data-contract checks against extracted exact listings.
Usage: python check_oracles.py NATIVE_OUTPUT_DIR
"""
import csv, hashlib, importlib, math, sys, tempfile
from datetime import datetime, timezone
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import pandas as pd
root=Path(sys.argv[1]).resolve()
passed=failed=0
def check(label, condition, detail=''):
    global passed,failed
    if condition: passed+=1
    else: failed+=1
    print('PASS' if condition else 'FAIL',label,detail)
def close(label,got,want):
    check(label,math.isclose(float(got),float(want),rel_tol=2e-12,abs_tol=2e-14),f'actual={got!r} expected={want!r}')
def reject(label,fn):
    try: x=fn()
    except ValueError: check(label,True,'ValueError')
    except Exception as e:check(label,False,repr(e))
    else:check(label,False,f'accepted: {str(x)[:700]}')
def load(n,name):
    sys.path.insert(0,str(root/f'{n:02d}'))
    sys.modules.pop(name,None)
    return importlib.import_module(name)
def file_call(data,fn):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'input.csv';p.write_bytes(data);return fn(p)
def frac(x):return F(str(x))
m=load(1,'alignment')
w=pd.Series([.6,.3,.1],index=['A','B','C']); r=pd.Series([0.,.1,-.05],index=['C','A','B'])
a,total=m.contributions(w,r); expected={k:frac(w[k])*frac(r[k]) for k in w.index}
for k,v in expected.items():close('7.1 aligned '+k,a.loc[k,'contribution'],v)
close('7.1 total',total,sum(expected.values()))
m=load(2,'series_lab'); a=m.holding_values(('ALPHA','BETA','CASH'),[600,300,100])
check('7.2 labels and metadata',list(a.index)==['ALPHA','BETA','CASH'] and a.index.name=='asset' and a.name=='opening_value')
close('7.2 total',a.sum(skipna=False),1000)
check('7.2 selection',list(a.loc[a>=300].index)==['ALPHA','BETA'])
m=load(3,'holdings'); f=m.fixture(); a,total=m.holdings_table(f)
vals=[frac(q)*frac(p) for q,p in zip(f.quantity,f.price)]
for k,v in zip(f.index,vals):close('7.3 value '+k,a.loc[k,'market_value'],v)
close('7.3 total',total,sum(vals))
m=load(4,'selection'); f=m.fixture(); a=m.select_assets(f,('CASH','ALPHA'),('price','market_value'))
check('7.4 requested order',list(a.index)==['CASH','ALPHA'] and list(a.columns)==['price','market_value'])
for k in a.index:
    for c in a.columns:close(f'7.4 {k}/{c}',a.at[k,c],f.at[k,c])
a.iloc[0,0]=-1;close('7.4 source ownership',f.at['CASH','price'],100)
m=load(5,'read_holdings'); raw=(root/'05/holdings.csv').read_bytes()
fn=lambda p:m.load_holdings(p,currency='USD',valuation_date='2026-01-30')
a,total,e=file_call(raw,fn); rows=list(csv.DictReader(raw.decode().splitlines()))
check('7.5 literal identifiers',list(a.index)==[x['asset'] for x in rows])
expected=[F(x['quantity'])*F(x['price']) for x in rows]
for row,v in zip(rows,expected):close('7.5 value '+row['asset'],a.loc[row['asset'],'market_value'],v)
close('7.5 total',total,sum(expected))
check('7.5 byte evidence',e['sha256']==hashlib.sha256(raw).hexdigest() and e['bytes']==len(raw) and e['rows']==len(rows))
for old,new in [(b'USD',b'USD\0EUR'),(b'100',b'100\0oops'),(b'00123',b'00123\0X'),(b'2026-01-30',b'2026-01-30\0wrong')]:
    reject(f'7.5 corrupted token {old!r}',lambda:file_call(raw.replace(old,new,1),fn))
quoted=raw.replace(b'00123,',b'"A,B",',1)
check('7.5 quoted comma retained',file_call(quoted,fn)[0].index[0]=='A,B')
m=load(6,'conversion'); a=m.convert_records(m.fixture())
check('7.6 identifiers',a.asset.tolist()==['00123','NA','BETA'])
check('7.6 lossless nullable counts',a.lot_count.iloc[0]==6 and pd.isna(a.lot_count.iloc[1]) and a.lot_count.iloc[2]==0 and str(a.lot_count.dtype)=='Int64')
check('7.6 Boolean mapping',a.reviewed.tolist()==[True,False,True])
for i,x in enumerate(['100.25','80','0']):close('7.6 price '+str(i),a.price.iloc[i],D(x))
f=m.fixture();f.loc[0,'lot_count']=str(2**63-1);check('7.6 exact Int64 max',m.convert_records(f).lot_count.iloc[0]==2**63-1)
f.loc[0,'lot_count']=str(2**63);reject('7.6 Int64 overflow',lambda:m.convert_records(f))
m=load(7,'missingness')
a,total,s=m.assess(w,r.drop('B'));check('7.7 absent versus missing',a.loc['B','absent_record'] and a.loc['B','missing_return'] and total is None)
check('7.7 coverage',s=={'expected':3,'observed':2,'missing':1,'absent':1,'complete':False})
a,total,s=m.assess(w,r);close('7.7 aligned complete total',total,sum(frac(w[k])*frac(r[k]) for k in w.index))
r2=r.copy();r2['B']=np.nan;a,total,s=m.assess(w,r2)
check('7.7 explicit missing is present',not a.loc['B','absent_record'] and a.loc['B','missing_return'] and total is None)
m=load(8,'cleaning');good,bad,log=m.clean(m.fixture())
check('7.8 accepted labels',good.asset.tolist()==['ALPHA','CASH'])
check('7.8 quarantine all duplicates and invalids',bad.source_row.tolist()==[1,2,4,5])
check('7.8 counts and audit ordinals',len(good)+len(bad)==len(log)==6 and log.source_row.tolist()==list(range(6)))
for row in good.itertuples():close('7.8 value '+row.asset,row.market_value,frac(row.quantity)*frac(row.price))
m=load(9,'time_index');f=m.fixture();reject('7.9 duplicate UTC instant',lambda:m.price_series(f))
f.loc[2,'timestamp']='2026-01-30T16:30:00+01:00';a=m.price_series(f)
expected=sorted([(datetime.fromisoformat(t.replace('Z','+00:00')).astimezone(timezone.utc),v) for t,v in zip(f.timestamp,f.price)])
for (t,v),(u,q) in zip(a.items(),expected):check('7.9 UTC '+str(t),t.to_pydatetime()==u and v==q)
m=load(10,'screen');f=m.fixture();a,e=m.screen(f)
eligible=sorted([(x.asset,x.market_value) for x in f.itertuples() if x.sector=='equity' and x.market_value>=300],key=lambda x:(-x[1],x[0]))
check('7.10 stable ties and counts',list(a.asset)==[x[0] for x in eligible[:2]] and e['eligible_rows']==len(eligible) and e['returned_rows']==2)
m=load(11,'grouping');f=m.fixture();a,total=m.summarize(f)
base=sum(frac(x) for x in f.opening_value);pnl=F(0)
for sector in set(f.sector):
    rows=[x for x in f.itertuples() if x.sector==sector]; op=sum(frac(x.opening_value) for x in rows); gain=sum(frac(x.opening_value)*frac(x.asset_return) for x in rows);pnl+=gain
    close('7.11 sector value '+sector,a.loc[sector,'opening_value'],op);close('7.11 sector pnl '+sector,a.loc[sector,'price_pnl'],gain);close('7.11 weight '+sector,a.loc[sector,'portfolio_weight'],op/base);close('7.11 contribution '+sector,a.loc[sector,'portfolio_contribution'],gain/base)
    if op:close('7.11 sector return '+sector,a.loc[sector,'sector_return'],gain/op)
    else:check('7.11 undefined zero-sector return',pd.isna(a.loc[sector,'sector_return']))
close('7.11 portfolio return',total,pnl/base)
m=load(12,'merging');h,q=m.fixture();audit,a,total=m.reconcile(h,q.iloc[::-1])
for row in h.itertuples():close('7.12 matched '+row.asset,a.loc[a.asset==row.asset,'market_value'].iloc[0],frac(row.quantity)*frac(q.loc[q.asset==row.asset,'price'].iloc[0]))
close('7.12 total',total,1000)
audit,a,total=m.reconcile(h,q.iloc[:2]);check('7.12 unmatched blocks valuation',a is None and total is None and (audit._merge=='left_only').sum()==1)
m=load(13,'resampling');f=m.fixture();start=pd.Timestamp('2026-01-30T14:00:00Z');end=pd.Timestamp('2026-01-30T16:00:00Z')
a=m.bars(f,start=start,end=end)
for t,row in a.iterrows():
    points=sorted([(time,frac(x.price),frac(x.volume)) for time,x in f.iterrows() if t-pd.Timedelta(minutes=30)<=time<t])
    check('7.13 event count '+str(t),row.event_count==len(points) and row.has_observations==bool(points))
    if not points:check('7.13 empty interval '+str(t),row[['open','high','low','close','volume']].isna().all())
    else:
        px=[x[1] for x in points]
        for col,val in zip(['open','high','low','close','volume'],[px[0],max(px),min(px),px[-1],sum(x[2] for x in points)]):close('7.13 '+str(t)+' '+col,row[col],val)
m=load(14,'windows');f=m.fixture();a=m.summaries(f);px=[frac(x) for x in f]
for i in range(len(px)):
    close('7.14 expanding '+str(i),a.expanding_mean.iloc[i],sum(px[:i+1])/(i+1))
    if i<2:check('7.14 warmup '+str(i),pd.isna(a.rolling_mean.iloc[i]) and pd.isna(a.rolling_std.iloc[i]))
    else:
        window=px[i-2:i+1];mean=sum(window)/3
        close('7.14 mean '+str(i),a.rolling_mean.iloc[i],mean)
        close('7.14 sample std '+str(i),a.rolling_std.iloc[i],math.sqrt(sum((x-mean)**2 for x in window)/2))
    if i<3:check('7.14 prior warmup '+str(i),pd.isna(a.prior_mean.iloc[i]))
    else:close('7.14 prior '+str(i),a.prior_mean.iloc[i],sum(px[i-3:i])/3)
m=load(15,'returns');f=m.fixture();a=m.transform(f)
check('7.15 initial missing',pd.isna(a.simple_return.iloc[0]) and pd.isna(a.log_return.iloc[0]))
for i in range(1,len(f)):
    ratio=frac(f.iloc[i])/frac(f.iloc[i-1])
    close('7.15 gross '+str(i),a.gross_return.iloc[i],ratio);close('7.15 simple '+str(i),a.simple_return.iloc[i],ratio-1)
    close('7.15 log '+str(i),a.log_return.iloc[i],(D(ratio.numerator)/D(ratio.denominator)).ln())
    close('7.15 cumulative '+str(i),a.cumulative_price_return.iloc[i],frac(f.iloc[i])/frac(f.iloc[0])-1)
    check('7.15 elapsed '+str(i),a.elapsed.iloc[i]==f.index[i]-f.index[i-1])
m=load(16,'panel');f,assets,times=m.fixture();p,r,c=m.panel(f,assets,times)
records={(x.time,x.asset):frac(x.price) for x in f.itertuples()}
def check_panel(label,p,r,c,assets,times,records):
    for i,t in enumerate(times):
        paired=i>0
        for asset in assets:
            now=records.get((t,asset)); prev=records.get((times[i-1],asset)) if i else None
            if now is None:check(f'{label} missing price {t}/{asset}',pd.isna(p.at[t,asset]))
            else:close(f'{label} price {t}/{asset}',p.at[t,asset],now)
            if now is None or prev is None:check(f'{label} unknown return {t}/{asset}',pd.isna(r.at[t,asset]));paired=False
            else:close(f'{label} adjacent {t}/{asset}',r.at[t,asset],now/prev-1)
        check(f'{label} complete interval {t}',bool(c.loc[t])==paired)
check_panel('7.16',p,r,c,assets,times,records)
# Import project's own local panel, not Section 7.16 module.
sys.modules.pop('panel',None)
m=load(17,'analyzer');raw=(root/'17/prices.csv').read_bytes()
fn=lambda p:m.analyze(p,assets,times)
a=file_call(raw,fn);records={(pd.Timestamp(x['time']),x['asset']):F(x['price']) for x in csv.DictReader(raw.decode().splitlines())}
check_panel('7.17',a['prices'],a['returns'],a['coverage']['complete_interval'],assets,times,records)
for asset in assets:
    observed=[t for t in times if (t,asset) in records]; path=len(observed)==len(times);s=a['summary'].loc[asset]
    check('7.17 path and observations '+asset,bool(s.complete_path)==path and s.observed_prices==len(observed))
    endpoint=records[times[-1],asset]/records[times[0],asset]-1
    close('7.17 endpoint '+asset,s.endpoint_return,endpoint)
    if path:close('7.17 linked '+asset,s.linked_return,endpoint)
    else:check('7.17 no linked path '+asset,pd.isna(s.linked_return))
check('7.17 byte evidence',a['evidence']['sha256']==hashlib.sha256(raw).hexdigest() and a['evidence']['records']==len(records))
for old,new in [(b'USD',b'USD\0EUR'),(b'100',b'100\0oops'),(b'ALPHA',b'ALPHA\0X'),(b'2026-01-30T16:00:00Z',b'2026-01-30T16:00:00Z\0wrong')]:
    reject(f'7.17 corrupted token {old!r}',lambda:file_call(raw.replace(old,new,1),fn))
leap_raw=b'time,asset,currency,price\n2026-01-30T16:00:60Z,ALPHA,USD,100\n2026-01-31T16:01:00Z,ALPHA,USD,110\n'
leap_grid=pd.to_datetime(['2026-01-30T16:01:00Z','2026-01-31T16:01:00Z'])
try:datetime.fromisoformat('2026-01-30T16:00:60+00:00')
except ValueError:print('Independent datetime rejects second=60')
reject('7.17 invalid second must not match normalized grid',lambda:file_call(leap_raw,lambda p:m.analyze(p,('ALPHA',),leap_grid)))
valid_raw=leap_raw.replace(b'16:00:60',b'16:01:00')
close('7.17 valid following minute control',file_call(valid_raw,lambda p:m.analyze(p,('ALPHA',),leap_grid))['summary'].iloc[0].linked_return,F(1,10))
print('TOTAL',passed,'passed',failed,'failed')
sys.exit(bool(failed))
