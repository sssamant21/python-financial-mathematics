"""Run from Book 1 root, after charts_review.py. Use a headless runtime."""
import csv, re, sys, types, math, statistics
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path
import audit as a
import numpy as np
import pandas as pd
q=a.q
def module(n):
    p=next(Path('chapter-08').glob(f'8.{n:02}-*.md'))
    s=p.read_text()
    fn,src=next(iter(a.files_for(8,n,False,s,a.blocks(s)).items()))
    m=types.ModuleType(fn[:-3])
    sys.modules[m.__name__]=m
    exec(compile(src,fn,'exec'),m.__dict__)
    return m
m={i:module(i) for i in range(1,14)}
cases=[]
def check(n,case,actual,expected):
    if not math.isclose(float(actual),float(expected),rel_tol=2e-12,abs_tol=1e-13):
        raise ArithmeticError((n,case,actual,expected))
    cases.append((f'8.{n}',case,float(actual),float(expected)))
_,indexed,returns=m[1].prepare(*m[1].fixture())
for i in range(3):
    check(1,f'index {i}',indexed[-1,i],120)
    check(1,f'known {i}',np.isfinite(returns[:,i]).sum(),[4,4,2][i])
for r in [-.125,0.,.05]:
    _,balances,gains=m[2].balance_schedule(1000,r,np.arange(5))
    for t in range(5):
        value=1000*(1+F(str(r)))**t
        check(2,f'{r} year {t}',balances[t],value)
        check(2,f'{r} gain {t}',gains[t],value-1000)
*_,x,y=m[3].prepare(*m[3].fixture())
check(3,'explicit separator',np.isnan(y).all(axis=1).sum(),1)
aligned,_,present=m[4].prepare(*m[4].fixture())
check(4,'observed rows',present.sum(),5)
check(4,'observed cells',aligned.notna().sum().sum(),9)
frame,endpoint=m[5].calculate(m[5].fixture())
check(5,'endpoint',endpoint,.08)
check(5,'strict path unavailable',pd.isna(frame.linked.iloc[-1]),1)
check(5,'known zero',frame.simple.iloc[-1],0)
hist=m[6].summarize(m[6].fixture(),np.array([-.1,-.02,0,.02,.1]))
for i,(count,width) in enumerate(zip([2,2,3,4],[8,2,2,8])):
    check(6,f'count {i}',hist['counts'][i],count)
    check(6,f'mass {i}',hist['mass'][i],F(count,11))
    check(6,f'density {i}',hist['density'][i],F(100*count,11*width))
_,_,report=m[7].prepare(*m[7].fixture())
check(7,'complete pairs',report['complete'],6)
check(7,'correlation',report['correlation'],statistics.correlation([-3,-2,0,1,2,3],[-2,-1,0,1.5,1,4]))
_,exp=m[8].summarize(*m[8].fixture())
for k,v in [('net_value',1000),('absolute_value_including_cash',1400),('risky_gross_over_net',1.2),('cash_value',200)]:check(8,k,exp[k],v)
fig,axes=m[9].build_figure()
for ax,side,premium in zip(axes,['call','put'],[6,4]):
    for j,line in enumerate(ax.lines[:2]):
        for terminal in [0,80,96,100,106,140,180]:
            idx=list(line.get_xdata()).index(terminal)
            intrinsic=max(terminal-100 if side=='call' else 100-terminal,0)
            check(9,f'{side} line {j} price {terminal}',line.get_ydata()[idx],100*(intrinsic-j*premium))
m[9].plt.close(fig)
fig,axes=m[10].build_figure()
with localcontext() as ctx:
    ctx.prec=50
    for axis,ax in enumerate(axes):
        for j,line in enumerate(ax.lines[:4]):
            for year in [0,1,5,10,20]:
                idx=list(line.get_xdata()).index(year)
                f=Decimal('0.05')
                factor=[1+f*year,(1+f)**year,(1+f/12)**(12*year),(f*year).exp()][j]
                check(10,f'axis {axis} curve {j} year {year}',line.get_ydata()[idx],1000*factor)
m[10].plt.close(fig)
rates,years,grid=m[11].balance_grid(1000,np.array([-.1,0.,.05,.1]),np.array([0,1,5,10]))
for i,r in enumerate(rates):
    for j,t in enumerate(years):check(11,f'{r} year {t}',grid[i,j],1000*(1+F(str(r)))**int(t))
obs,missing,_=m[12].prepare(*m[12].fixture())
check(12,'observed',len(obs),4)
check(12,'unknown',len(missing),1)
check(12,'zero retained',obs['return'].eq(0).sum(),1)
prices=pd.DataFrame({'ALPHA':[100.,110.,99.,np.nan,108.,108.],'BETA':[200.,202.,204.,206.,208.,210.]},index=pd.date_range('2026-01-01',periods=6,tz='UTC'))
result=m[13].analyze(prices)
check(13,'pairs',len(result['pairs']),3)
check(13,'linked beta',result['linked'].BETA.iloc[-1],F(1,20))
check(13,'alpha after gap',result['linked'].ALPHA.iloc[3:].isna().sum(),3)
for j,col in enumerate(prices):
    for i in range(1,6):
        before,after=prices.iloc[i-1,j],prices.iloc[i,j]
        if math.isfinite(before+after):
            check(13,f'{col} interval {i}',result['returns'].iloc[i,j],F(int(after),int(before))-1)
questions=re.findall(r'^## Problem (\d+) — (.*)$',next(Path('chapter-08').glob('8.14-ex*')).read_text(),re.M)
answers=re.findall(r'^### (\d+)\. (.*)$',next(Path('chapter-08').glob('8.14-sol*')).read_text(),re.M)
if len(questions)!=20 or questions!=answers:raise ValueError('exercise heading mismatch')
with (q/'chart_checks.csv').open('w') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['section','case','actual','reference'])
    w.writerows(cases)
rows=list(csv.DictReader((q/'sections.csv').open()))
for row in rows:
    sid=row['section']
    if not sid.startswith('8.'):continue
    if row['blob']!=a.blob(Path(row['path'])):raise ValueError(sid)
    row['benchmarks']=sum(c[0]==sid for c in cases)
    if row['benchmarks']:row['math_finance']='selected chart checks only'
    if row['url_count']!='0':row['sources']='retrieved, see chart_sources.tsv'
    if sid.startswith('8.14'):row['explanation']='20 exercise headings matched'
with (q/'sections.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
print(len(cases),len(set(c[0] for c in cases)))
