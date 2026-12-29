"""Independent deterministic checks on exact manuscript listings, Book 1 root."""
from fractions import Fraction as F
from pathlib import Path
from math import prod, sqrt, isclose
import sys, types, csv, re
import numpy as np
import audit as a
q=a.q
results=[]
def module(n,folder=Path('chapter-06')):
    p=next(folder.glob(f'6.{n:02}-*.md'))
    m=types.ModuleType(f'section_{n}')
    sys.modules[m.__name__]=m
    exec(compile(a.blocks(p.read_text())[0],str(p),'exec'),m.__dict__)
    return m
m={i:module(i) for i in range(1,17)}
def check(n,label,actual,expected,atol=1e-13):
    actual=float(actual)
    if not isclose(actual,float(expected),abs_tol=atol,rel_tol=2e-12):
        raise ArithmeticError((n,label,actual,expected))
    results.append((f'6.{n}',label,actual,float(expected),atol))
def arr(x):return np.array(x,dtype=np.float64)
ids=('A','B','C')
for ratio in [F(0),F(1,2),F(1),F(9,8),F(2)]:
    start=[128,64,32]
    end=[int(i*ratio) for i in start]
    quantity=[2,-3,0]
    gain=m[5].position_changes(arr(quantity),arr(start),arr(end))['pnl']
    shock=m[6].scenario_pnl(arr(quantity),arr(start),arr([ratio-1]))[0]
    returns=m[1].price_returns(arr(start),arr(end))
    for i in range(3):
        case=f'{ratio} asset {i}'
        check(1,case,returns[i],ratio-1)
        for n,r in [(5,gain),(6,shock),(15,m[15].python_lists(quantity,start,end))]:
            check(n,case,r[i],quantity[i]*end[i]-quantity[i]*start[i])
for i,t in enumerate(('-1','-0.125','0','0.000001','1')):
    check(3,t,m[3].rate_vector((t,))[0],F(t),0)
for d in (0,1):
    totals=[-60,0,60,120]
    s=m[7].summarize(arr([[-100,40],[0,0],[100,-40],[200,-80]]),ddof=d)
    check(7,f'mean {d}',s['mean'],30)
    check(7,f'std {d}',s['std'],sqrt((sum(x*x for x in totals)-4*30**2)/(4-d)))
periods=np.array([0,1,3,9],dtype=np.int64)
for i,x in enumerate(m[8].cashflow_schedule(periods,arr([-100,10,15,90]))['cumulative']):
    check(8,str(i),x,[-100,-90,-75,15][i])
prices=[100,110,99,120]
path=m[9].return_path(periods,arr(prices))
for i in range(3):
    check(9,f'growth {i}',path['growth'][i],F(prices[i+1],100))
    check(9,f'return {i}',path['simple'][i],F(prices[i+1],prices[i])-1)
for j,rates in enumerate([[.125,-.25,0.],[-1.,-1.,-1.],[0.,0.,0.]]):
    weights=arr([.5,.25,.25])
    expected=sum(F(x)*w for x,w in zip(rates,[2,1,1]))/4
    check(10,str(j),m[10].contributions(weights,ids,arr(rates),ids)['portfolio_return'],expected)
    check(11,str(j),m[11].allocation_scenarios(arr([rates]),ids,('S',),weights[None,:],ids,('P',))['returns'][0,0],expected)
for x,y in [(2,1),(-3,4),(0,0),(7,-5)]:
    units=m[12].solve_payoffs(arr([[2,1],[1,3]]),arr([2*x+y,x+3*y]))['units']
    for i,z in enumerate((x,y)):check(12,str((x,y,i)),units[i],z)
for seq in [[1e-17]*3,[.5,-.5],[.125]*12,[0.]]:
    check(14,str(seq),m[14].linked_return(arr(seq)),prod(1+F(str(v)) for v in seq)-1,0)
for name,opening,closing in [('gain',[10**16,1],[10**16,2]),('loss',[10**16,2],[10**16,1]),('flat',[100,70],[100,70]),('zero',[20,80],[0,0])]:
    r=m[16].calculate(ids[:2],[1,1],opening,ids[:2],(name,),[closing])
    delta=sum(closing)-sum(opening)
    check(16,name,r.pnl[0],delta,0)
    check(16,name+' rate',r.portfolio_returns[0],F(delta,sum(opening)),0)
if len(sys.argv)>1:
    old=module(16,Path(sys.argv[1]))
    print('Baseline gain:',old.calculate(ids[:2],[1,1],[1e16,1],ids[:2],('gain',),[[1e16,2]]).pnl[0])
for n in range(1,21):
    for kind,slug in [('Problem','exercises'),('Solution','solutions')]:
        text=next(Path('chapter-06').glob('6.17-'+slug+'*')).read_text()
        heading=re.search(f'^### {kind} {n:02} — (.+)$',text,re.M)
        if not heading:raise ValueError(n)
        if kind=='Problem':title=heading[1]
        elif title!=heading[1]:raise ValueError(n)
with (q/'numpy_checks.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['section','case','actual','reference','absolute_tolerance'])
    w.writerows(results)
rows=list(csv.DictReader((q/'sections.csv').open()))
for row in rows:
    sid=row['section']
    if not sid.startswith('6.'):continue
    if row['blob']!=a.blob(Path(row['path'])):raise ValueError(sid)
    count=sum(x[0]==sid for x in results)
    row['benchmarks']=count
    if count:row['math_finance']='selected checks in numpy_checks.csv'
    if row['url_count']!='0':row['sources']='retrieval only, see numpy_sources.tsv'
    if sid.startswith('6.17'):row['explanation']='20 prompts and answers matched'
    if sid=='6.16':row['explanation']='small P&L example corrected, review open'
with (q/'sections.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
print(len(results),len(set(x[0] for x in results)))
