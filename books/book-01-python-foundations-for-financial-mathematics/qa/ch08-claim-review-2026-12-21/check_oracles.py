"""Independent scalar arithmetic and contract comparisons against extracted chapter listings.
Usage: python check_oracles.py NATIVE_OUTPUT_DIR
"""
from pathlib import Path
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import importlib, math, sys, hashlib, json, csv
from zoneinfo import ZoneInfo
import numpy as np
import pandas as pd
root=Path(sys.argv[1]).resolve()
passes=failures=0
def check(label,condition,detail=''):
    global passes,failures
    if condition: passes+=1
    else: failures+=1
    print('PASS' if condition else 'FAIL',label,detail)
def close(label,actual,expected):
    check(label,math.isclose(float(actual),float(expected),rel_tol=2e-12,abs_tol=2e-14),f'actual={actual!r} expected={expected!r}')
def reject(label,fn):
    try: value=fn()
    except ValueError: check(label,True,'ValueError'); return
    except Exception as e: check(label,False,repr(e)); return
    check(label,False,repr(value))
def mod(n,name):
    sys.path.insert(0,str(root/f'{n:02d}'))
    return importlib.import_module(name)
def dec(x): return D(str(x))
m=mod(1,'visualization_purpose'); d,p,n=m.fixture(); _,ix,r=m.prepare(d,p,n)
for j in range(p.shape[1]):
    for i in range(len(d)):
        if math.isnan(p[i,j]): check(f'8.1 gap {i},{j}',math.isnan(ix[i,j]))
        else: close(f'8.1 index {i},{j}',ix[i,j],100*F(str(p[i,j]))/F(str(p[0,j])))
        if i:
            if math.isnan(p[i,j]) or math.isnan(p[i-1,j]): check(f'8.1 adjacent gap {i},{j}',math.isnan(r[i-1,j]))
            else: close(f'8.1 adjacent {i},{j}',r[i-1,j],F(str(p[i,j]))/F(str(p[i-1,j]))-1)
for a,b in [(1.,1e-17),(1e308,1e-308)]:
    ratio=F.from_float(b)/F.from_float(a)
    reject(f'8.1 positive ratio unrepresentable return/index {a},{b} (ratio positive={ratio>0})',lambda: m.prepare(np.array([0,1]),np.array([[a],[b]]),('A',)))
m=mod(2,'matplotlib_fundamentals')
for rate in ['.05','0','-.1']:
    _,b,g=m.balance_schedule(1000,float(rate),np.arange(5))
    for i in range(5):
        e=D(1000)*(1+D(rate))**i
        close(f'8.2 balance {rate}/{i}',b[i],e); close(f'8.2 gain {rate}/{i}',g[i],e-1000)
tiny=math.ulp(0.)
with localcontext() as ctx:
    ctx.prec=100
    print('Positive theoretical tiny balance',D.from_float(tiny)*D('.25'))
reject('8.2 tiny positive balance must not round to zero',lambda:m.balance_schedule(tiny,-.75,np.arange(2)))
m=mod(3,'line_charts'); d,v,q=m.fixture(); _,vv,qq,x,y=m.prepare(d,v,q)
check('8.3 exact expanded x-grid',x.tolist()==[0,1,3,4,7,7,8])
check('8.3 inserted NaN break and source absence',np.isnan(y[4]).all() and np.isnan(y[3,0]) and y[3,1]==1015)
check('8.3 source values and shares unchanged',np.array_equal(v,vv,equal_nan=True) and np.array_equal(q,qq))
m=mod(4,'time_series_charts'); s,e=m.fixture(); a,ix,present=m.prepare(s,e)
for i,t in enumerate(e):
    check(f'8.4 presence {i}',present.iloc[i]==(t in s.index))
    for col in s:
        value=s.at[t,col] if t in s.index else math.nan
        if math.isnan(value): check(f'8.4 missing {i}/{col}',math.isnan(a.at[t,col]) and math.isnan(ix.at[t,col]))
        else: close(f'8.4 index {i}/{col}',ix.at[t,col],100*F(str(value))/F(str(s.iloc[0][col])))
local=[t.to_pydatetime().astimezone(ZoneInfo('America/New_York')) for t in e]
check('8.4 repeated local hour distinct offsets',local[1].hour==local[2].hour==1 and local[1].utcoffset()!=local[2].utcoffset())
m=mod(5,'return_charts'); s=m.fixture(); a,ep=m.calculate(s)
for i in range(1,len(s)):
    x,y=s.iloc[i-1:i+1]
    if pd.isna(x) or pd.isna(y): check(f'8.5 gap {i}',math.isnan(a.simple.iloc[i]) and math.isnan(a.log.iloc[i]))
    else:
        close(f'8.5 simple {i}',a.simple.iloc[i],F(str(y))/F(str(x))-1)
        close(f'8.5 log {i}',a.log.iloc[i],(dec(y)/dec(x)).ln())
    if s.iloc[:i+1].isna().any(): check(f'8.5 strict gap {i}',math.isnan(a.linked.iloc[i]))
    else: close(f'8.5 linked {i}',a.linked.iloc[i],F(str(y))/F(str(s.iloc[0]))-1)
close('8.5 endpoint',ep,F(8,100))
m=mod(6,'return_histograms'); v=m.fixture()
for edges in [[-.1,-.05,0,.05,.1],[-.1,-.02,0,.02,.1]]:
    a=m.summarize(v,np.array(edges)); observed=[dec(x) for x in v if not math.isnan(x)]
    for i,(l,h) in enumerate(zip(edges,edges[1:])):
        count=sum(dec(l)<=x and (x<dec(h) or (i==len(edges)-2 and x==dec(h))) for x in observed)
        close(f'8.6 count {edges}/{i}',a['counts'][i],count)
        close(f'8.6 mass {edges}/{i}',a['mass'][i],F(count,len(observed)))
        close(f'8.6 density {edges}/{i}',a['density'][i],D(count)/len(observed)/(dec(h)-dec(l)))
    check('8.6 missing denominator',a['total']==13 and a['missing']==2)
m=mod(7,'scatter_relationships'); b,a,g=m.fixture(); _,pairs,report=m.prepare(b,a,g)
expected=[(t,dec(b[t]),dec(a[t])) for t in g if t in b.index and t in a.index and not (pd.isna(b[t]) or pd.isna(a[t]))]
check('8.7 labels and sample count',list(pairs.index)==[t for t,x,y in expected] and report['excluded']==len(g)-len(expected))
xs=[x for t,x,y in expected]; ys=[y for t,x,y in expected]
dx=[x-sum(xs)/len(xs) for x in xs]; dy=[y-sum(ys)/len(ys) for y in ys]
close('8.7 Pearson centered crossproduct',report['correlation'],sum(x*y for x,y in zip(dx,dy))/(sum(x*x for x in dx)*sum(y*y for y in dy)).sqrt())
m=mod(8,'portfolio_visualizations'); h,t=m.fixture(); a,report=m.summarize(h,t)
vals={key:dec(row.quantity)*dec(row.price) for key,row in h.iterrows()}; net=sum(vals.values()); ab=sum(abs(x) for x in vals.values())
for key,v in vals.items():
    close(f'8.8 value {key}',a.at[key,'value'],v); close(f'8.8 weight {key}',a.at[key,'weight'],v/net); close(f'8.8 share {key}',a.at[key,'absolute_share'],abs(v)/ab)
close('8.8 net',report['net_value'],net); close('8.8 gross excluding cash',report['risky_gross_over_net'],sum(abs(v) for k,v in vals.items() if k!='CASH')/net)
for all_missing in [False,True]:
    bad=h.copy(); bad['currency']=bad.currency.astype('string')
    if all_missing: bad['currency']=pd.Series(pd.NA,index=bad.index,dtype='string')
    else: bad.loc['ALPHA','currency']=pd.NA
    reject(f'8.8 nullable currency missing all={all_missing}',lambda:m.summarize(bad,t))
good=h.copy(); good['kind']=good.kind.astype('string'); good['currency']=good.currency.astype('string')
try: actual=m.summarize(good,t)[1]['net_value']; close('8.8 valid nullable string columns',actual,net)
except Exception as e: check('8.8 valid nullable string columns',False,repr(e))
m=mod(9,'payoff_diagrams'); s=np.array([0.,96.,100.,103.,106.,120.])
for kind,premium in [('call',6),('put',4)]:
    for n in [-2,0,1]:
        _,pay,prof=m.option_result(s,100,premium,kind,n,100)
        for i,x in enumerate(s):
            intrinsic=max(int(x)-100,0) if kind=='call' else max(100-int(x),0)
            close(f'8.9 {kind}/{n}/{x} payoff',pay[i],100*n*intrinsic)
            close(f'8.9 {kind}/{n}/{x} profit',prof[i],100*n*(intrinsic-premium))
m=mod(10,'growth_curves')
for rate in ['.05','0','-.1']:
    for convention,f in [('simple',1),('periodic',1),('periodic',12),('continuous',1)]:
        t,b=m.growth(1000,float(rate),np.arange(5),convention,f)
        for i,value in enumerate(b):
            r=D(rate)
            e=D(1000)*(1+r*i if convention=='simple' else (1+r/f)**(i*f) if convention=='periodic' else (r*i).exp())
            close(f'8.10 {rate}/{convention}/{f}/{i}',value,e)
m=mod(11,'scenario_charts'); rates=np.array([-.5,0.,.05,1.]); years=np.array([0,1,10,50]); _,_,grid=m.balance_grid(1000,rates,years)
for i,r in enumerate(rates):
    for j,n in enumerate(years): close(f'8.11 grid {r}/{n}',grid[i,j],D(1000)*(1+dec(r))**int(n))
rows,base=m.scenario_table()
baseline=D(1000)*D('1.05')**10
close('8.11 scenario base',base,baseline)
for label,r,n,v,diff in rows:
    expected=D(1000)*(1+dec(r))**n
    close(f'8.11 {label}',v,expected); close(f'8.11 {label} difference',diff,expected-baseline)
reject('8.11 tiny positive balance must not round to zero',lambda:m.balance_grid(tiny,np.array([-.5]),np.array([2])))
m=mod(12,'chart_design'); v,s,e=m.fixture(); a,missing,t=m.prepare(v,s,e)
check('8.12 observed sorting and missing label',a.asset.tolist()==['DELTA','ALPHA','GAMMA','BETA'] and missing==['EPSILON'])
check('8.12 actual zero retained',a.loc[a.asset=='GAMMA','return'].iloc[0]==0)
m=mod(13,'dashboard'); folder=root/'13'; grid=pd.date_range('2026-01-01T00:00:00Z',periods=6,freq='D')
p,meta=m.load_prices(folder/'prices.csv',grid); a=m.analyze(p)
with (folder/'prices.csv').open() as f:
    records={(pd.Timestamp(row['timestamp']),row['asset']):F(row['price']) for row in csv.DictReader(f)}
pair_count=0
for i,t in enumerate(grid):
    complete=i>0
    for asset in ['ALPHA','BETA']:
        cur=records.get((t,asset)); start=records[(grid[0],asset)]
        if cur is None: check(f'8.13 absent price {asset}/{i}',math.isnan(a['indexed'].at[t,asset]))
        else: close(f'8.13 indexed {asset}/{i}',a['indexed'].at[t,asset],100*cur/start)
        prev=records.get((grid[i-1],asset)) if i else None
        if prev is None or cur is None:
            check(f'8.13 unknown return {asset}/{i}',math.isnan(a['returns'].at[t,asset])); complete=False
        else: close(f'8.13 adjacent {asset}/{i}',a['returns'].at[t,asset],cur/prev-1)
        if all((x,asset) in records for x in grid[:i+1]): close(f'8.13 strict {asset}/{i}',a['linked'].at[t,asset],cur/start-1)
        else: check(f'8.13 strict gap {asset}/{i}',math.isnan(a['linked'].at[t,asset]))
    pair_count+=complete
check('8.13 coverage',a['report']['observed_price_cells']==len(records)==11 and a['report']['complete_pair_intervals']==pair_count==3 and a['report']['full_linked_paths']==1)
print('TOTAL',passes,'passed',failures,'failed')
sys.exit(bool(failures))
