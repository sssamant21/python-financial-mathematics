"""Check Chapter 7 using scalar benchmarks and explicit gap and identity rules."""
from fractions import Fraction as F
from itertools import permutations
from math import isclose
import audit as a
import sys, types, re, csv, tempfile
from pathlib import Path
import pandas as pd
import numpy as np
q=a.q
rows=list(csv.DictReader((q/'sections.csv').open()))
def load(n,folder=Path('chapter-07')):
    p=next(folder.glob(f'7.{n:02}-*.md'))
    s=p.read_text()
    files=a.files_for(7,n,False,s,a.blocks(s))
    key=next(k for k in files if k.endswith('.py') and not k.startswith('test_'))
    module=types.ModuleType(key[:-3])
    sys.modules[module.__name__]=module
    exec(compile(files[key],key,'exec'),module.__dict__)
    return module
m={n:load(n) for n in range(1,18)}
results=[]
def check(n,label,got,want):
    if isinstance(want,str):
        passed=str(got)==want
    else:
        passed=isclose(float(got),float(want),rel_tol=1e-12,abs_tol=0)
    if not passed:raise ValueError((n,label,got,want))
    results.append((f'7.{n}',label,got,want))
weights=pd.Series([.6,.3,.1],index=['A','B','C'])
rates={'A':.1,'B':-.05,'C':0.}
for order in permutations(rates):
    r=pd.Series([rates[k] for k in order],index=order)
    check(1,''.join(order),m[1].contributions(weights,r)[1],F(45,1000))
    check(7,''.join(order),m[7].assess(weights,r)[1],F(45,1000))
for label,v in [('absent',r.drop('A')),('missing',r.mask(r.index=='B'))]:
    check(7,label,m[7].assess(weights,v)[1],'None')
def probes(mod):
    for x in ([True,2],np.ma.array([500,2],mask=[True,False]),pd.Series([4,8],index=['B','A'])):
        try:yield str(mod.holding_values(('A','B'),x).tolist())
        except ValueError:yield 'rejected'
for i,result in enumerate(probes(m[2])):check(2,str(i),result,'rejected')
check(3,'opening',m[3].holdings_table(m[3].fixture())[1],1000)
check(4,'order',','.join(m[4].select_assets(m[4].fixture(),('CASH','ALPHA'),('price',)).index),'CASH,ALPHA')
with tempfile.TemporaryDirectory() as td:
    path=Path(td)/'snapshot.csv'
    path.write_text('asset,quantity,price,currency,valuation_date\nNA,0.0000000000000000001,100,USD,2026-01-30\n')
    def amount(mod):return mod.load_holdings(path,currency='USD',valuation_date='2026-01-30')[1]
    if len(sys.argv)>1:
        old=Path(sys.argv[1])
        print('Original 7.2',list(probes(load(2,old))),'7.5 total',amount(load(5,old)))
    check(5,'small quantity',amount(m[5]),F(1,10**17))
    data=m[6].fixture()
    data.loc[0,'price']='0.0000000000000000001'
    check(6,'small price',m[6].convert_records(data)['price'].iloc[0],F(1,10**19))
    csv_text=a.blocks(next(Path('chapter-07').glob('7.17-*')).read_text(),'csv')[0]
    path.write_text(csv_text)
    raw,assets,times=m[16].fixture()
    wide,returns,complete=m[16].panel(raw,assets,times)
    check(16,'no bridged interval',int(returns.BETA.count()),0)
    check(16,'complete intervals',int(complete.sum()),0)
    report=m[17].analyze(path,assets,times)
    check(17,'endpoint only',report['summary'].at['BETA','endpoint_return'],F(1,10))
    check(17,'gap blocks linking',str(pd.isna(report['summary'].at['BETA','linked_return'])),'True')
    check(17,'linked complete path',report['summary'].at['ALPHA','linked_return'],F(-1,100))
    if not report['prices'].equals(wide) or not report['returns'].equals(returns):raise ValueError('panel mismatch')
    check(17,'panel and analyzer agreement','equal','equal')
good,bad,log=m[8].clean(m[8].fixture())
check(8,'accepted',len(good),2)
check(8,'rejected',len(bad),4)
try:m[9].price_series(m[9].fixture())
except ValueError:check(9,'duplicate UTC','rejected','rejected')
else:raise ValueError('duplicate instant accepted')
check(10,'tie break',','.join(m[10].screen(m[10].fixture())[0]['asset']),'ALPHA,BETA')
check(11,'sector attribution',m[11].summarize(m[11].fixture())[1],F(45,1000))
h,quotes=m[12].fixture()
check(12,'quote order',m[12].reconcile(h,quotes.iloc[::-1])[2],1000)
check(12,'incomplete quotes',m[12].reconcile(h,quotes.iloc[:-1])[2],'None')
bars=m[13].bars(m[13].fixture(),start=pd.Timestamp('2026-01-30T14:00Z'),end=pd.Timestamp('2026-01-30T16:00Z'))
for i,c in enumerate([2,1,0,1]):check(13,'bin '+str(i),bars.event_count.iloc[i],c)
s=m[14].summaries(m[14].fixture())
for i in range(2,5):
    check(14,'window '+str(i),s.rolling_mean.iloc[i],98+2*i)
    check(14,'sample sd '+str(i),s.rolling_std.iloc[i],2)
for prices in ([100,110,99],[80,40,60],[100,100,100],[30,45,90]):
    prices_series=pd.Series(prices,index=times)
    t=m[15].transform(prices_series)
    for i in (1,2):
        check(15,str((prices,i,'interval')),t.simple_return.iloc[i],F(prices[i],prices[i-1])-1)
        check(15,str((prices,i,'endpoint')),t.cumulative_price_return.iloc[i],F(prices[i],prices[0])-1)
for kind,slug in [('Problem','exercises'),('Solution','solutions')]:
    txt=next(Path('chapter-07').glob('7.18-'+slug+'*')).read_text()
    headings=re.findall(r'^### '+kind+r' (\d+) — (.+)$',txt,re.M)
    if [int(v[0]) for v in headings]!=list(range(1,21)):raise ValueError(kind)
    if kind=='Problem':questions=headings
    elif questions!=headings:raise ValueError('exercise mismatch')
with (q/'pandas_checks.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['section','case','actual','expected'])
    w.writerows(results)
for row in rows:
    sid=row['section']
    if not sid.startswith('7.'):continue
    if row['blob']!=a.blob(Path(row['path'])):raise ValueError(sid)
    count=sum(x[0]==sid for x in results)
    row['benchmarks']=count
    if count:row['math_finance']='selected numerical and data checks only'
    if row['url_count']!='0':row['sources']='retrieved, see pandas_sources.tsv'
    if sid.startswith('7.18'):row['explanation']='20 prompt headings matched to answers'
    if sid in ('7.2','7.5'):row['explanation']='input policy updated, review open'
with (q/'sections.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
print(len(results),len(set(r[0] for r in results)))
