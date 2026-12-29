"""Run from Book 1 root after returns_review.py. Execute only trusted manuscript code."""
import csv
import math
import sys
import types
from collections import Counter
from decimal import Decimal as D, getcontext
from datetime import date, timedelta
from pathlib import Path

import audit as a

getcontext().prec = 80
tracker = a.q / 'sections.csv'
rows = list(csv.DictReader(tracker.open()))
modules = {}
results = []
for row in rows:
    if row['section'].startswith('13.'):
        i = int(row['section'][3:])
        p = Path(row['path'])
        if a.blob(p) != row['blob']:
            raise RuntimeError(p)
        mod = types.ModuleType(f'returns{i}')
        sys.modules[mod.__name__] = mod
        exec(compile(a.blocks(p.read_text())[-1], str(p), 'exec'), mod.__dict__)
        modules[i] = mod

m = modules


def check(i, label, actual, expected, exact=False):
    ok = actual == expected if exact else math.isclose(
        actual, float(expected), rel_tol=2e-12, abs_tol=2e-12)
    if not ok:
        raise ValueError(i, label, actual, expected)
    results.append((f'13.{i}', label, actual, expected, 'exact' if exact else 'close'))


def mean(xs):
    return sum(xs)/len(xs)


def stdev(xs):
    return (sum((x-mean(xs))**2 for x in xs)/(len(xs)-1)).sqrt()


def prior(section):
    row = next(r for r in rows if r['section']==section)
    path = Path(row['path'])
    if a.blob(path) != row['blob']:
        raise RuntimeError(path)
    mod = types.ModuleType('prior'+section)
    exec(compile(a.blocks(path.read_text())[0],str(path),'exec'),mod.__dict__)
    return mod


table = next(Path('chapter-13').glob('13.15-*')).read_text().splitlines()
benchmark = [D(i)/100 for i in (2,-1,2,-1,1,1)]
for name, series in [('A',[3,-2,4,-1,2,1]),('B',[2,-1,3,-2,1,2]),
                     ('loss',[-30,10,5,-4]),('volatile',[50,-50,20,-20]),
                     ('small',[.001,-.001,.002,-.002]),('gain',[1,2,3,4])]:
    xs = [D(str(v))/100 for v in series]
    rs = list(map(float,xs))
    path = [D(100)]
    for x in xs:
        path.append(path[-1]*(1+x))
    drawdowns = [v/max(path[:j+1])-1 for j,v in enumerate(path)]
    factor = path[-1]/100
    geo = factor**(D(1)/len(xs))-1
    ann = factor**(D(12)/len(xs))-1
    vol = stdev(xs)
    risk = D(12).sqrt()
    sharpe = (mean(xs)-D('.002'))*risk/vol
    downside = mean([min(D(0),x)**2 for x in xs]).sqrt()
    for i,fn in [(1,m[1].compound_returns),(2,m[2].link_returns),(3,m[3].linked_return),
                 (4,m[4].linked_simple),(5,m[5].cumulative_return),(7,m[7].link_total_returns),
                 (8,m[8].cumulative_return),(9,m[9].link_returns),(14,m[14].link),(15,m[15].cumulative)]:
        check(i,name+' linked',fn(rs),factor-1)
    for i in [3,5,8,14,15]:
        fn = m[i].geometric_mean if i<14 else m[i].geometric
        check(i,name+' geometric',fn(rs),geo)
    check(3,name+' gross',m[3].linked_factor(rs),factor)
    check(4,name+' log',m[4].sum_log_returns(rs),factor.ln())
    check(5,name+' annual',m[5].annualized_return(rs,12),ann)
    check(6,name+' annual',m[6].annualize_periods(rs,12),ann)
    check(8,name+' arithmetic',m[8].arithmetic_mean(rs),mean(xs))
    check(11,name+' volatility',m[11].sample_volatility(rs),vol)
    check(11,name+' population',m[11].population_volatility(rs),vol*(D(len(xs)-1)/len(xs)).sqrt())
    check(11,name+' downside',m[11].downside_deviation(rs),downside)
    check(12,name+' max drawdown',m[12].max_drawdown(list(map(float,path))),min(drawdowns))
    check(13,name+' max drawdown',m[13].max_drawdown(rs),min(drawdowns))
    check(13,name+' Sharpe',m[13].sharpe_ratio(rs,.002,12),sharpe)
    if downside:
        check(13,name+' Sortino',m[13].sortino_ratio(rs,0,12),mean(xs)*risk/downside)
    report = m[14].report(rs,.002)
    for key,ref in [('annualized_volatility',vol*risk),('annualized_sharpe',sharpe),
                    ('arithmetic',mean(xs)),('maximum_drawdown',min(drawdowns))]:
        check(14,name+' '+key,report[key],ref)
    check(15,name+' Sharpe',m[15].sharpe(rs,.002,12),sharpe)
    for j,dd in enumerate(drawdowns):
        for i in (14,15):
            check(i,f'{name} drawdown {j}',m[i].drawdowns(rs)[j],dd)
    if name in ['A','B']:
        active = [x-y for x,y in zip(xs,benchmark,strict=True)]
        ratio = mean(active)*risk/stdev(active)
        check(13,name+' IR',m[13].information_ratio(list(map(float,active)),12),ratio)
        for key,v in [('Geometric monthly mean',geo),('Cumulative six-month return',factor-1),
                      ('Monthly sample volatility',vol),('Annualized volatility',vol*risk),
                      ('Maximum drawdown',min(drawdowns)),('Annualized Sharpe',sharpe),
                      ('Monthly downside deviation',downside),('Annualized Sortino',mean(xs)*risk/downside),
                      ('Annualized information ratio',ratio)]:
            line = next(line for line in reversed(table) if line.startswith('| '+key+' |'))
            token = line.split('|')[2 if name=='A' else 3].strip().replace('−','-')
            expected = f'{v*100:.2f}%' if key=='Maximum drawdown' else (f'{v*100:.6f}%' if '%' in token else f'{v:.6f}')
            check(15,name+' printed '+key,token,expected,True)

for i,fn in [(9,m[9].exact_twr),(14,m[14].twr),(15,m[15].twr)]:
    for amount in [-50,0,100,1000]:
        events = [(110,amount),((110+amount)*.9,0)]
        check(i,f'neutralize flow {amount}',fn(100,events),-.01)
check(9,'Dietz',m[9].modified_dietz(100,180,[(50,.5)]),D(30)/125)
for i,fn in [(1,m[1].holding_period_return),(2,m[2].total_return),(7,m[7].holding_period_total_return)]:
    check(i,'net income',fn(100,98,5,1),.02)
check(7,'reinvest',m[7].reinvested_shares(100,2,50),104)
check(7,'split',m[7].split_adjusted_price_return(100,50,2),0)
check(1,'real return',m[1].real_return(.1,.03),D('1.1')/D('1.03')-1)
check(2,'FX',m[2].fx_converted_return(.1,-.05),.045)
check(4,'FX log',m[4].domestic_log_return(.1,-.05),D('1.045').ln())
check(6,'leap year',m[6].annualize_dates(.1,date(2024,1,1),date(2025,1,1)),D('1.1')**(D(365)/366)-1)
check(6,'nominal conversion',m[6].effective_from_nominal(.12,12),D('1.01')**12-1)
check(12,'recovery',m[12].recovery_gain(-.5),1)
check(13,'linear beta',m[13].beta([.02,.06,-.04],[.01,.03,-.02]),2)

periodic = prior('10.13')
dated = prior('10.11')
first,last = date(2025,1,1),date(2026,1,1)
offset = [(first,-100),(last,1e16),(last,-1e16+120)]
for i,fn in [(10,m[10].xnpv),('10.11',dated.xnpv)]:
    check(10,f'{i} offset XNPV',fn(.1,offset),D(100)/11)
check(10,'offset XIRR',m[10].xirr_bisection(offset),.2)
check(10,'360 periods',m[10].irr_bisection([-100]+[0]*359+[200]),D(2)**(D(1)/360)-1)
for lo,hi,root in [(0,.15,.1),(.15,.3,.2)]:
    # For x = 1+r the polynomial is -100(x-1.1)(x-1.2).
    for i,fn in [(10,m[10].irr_bisection),(14,m[14].irr),(15,m[15].irr),('10.13',periodic.irr_bisect)]:
        check(i if isinstance(i,int) else 10,f'{i} multiple IRR {lo}',fn([-100,230,-132],lo,hi),root)

def solve(values, times):
    # Newton iteration on the log growth rate, independent of lab bisection.
    z = D(0)
    for _ in range(15):
        pv = [D(v)*(-z*t).exp() for v,t in zip(values,times,strict=True)]
        z += sum(pv)/sum(t*x for x,t in zip(pv,times,strict=True))
    if abs(sum(pv))>D('1e-50'):
        raise ArithmeticError('reference residual')
    return z.exp()-1


dates = [first,date(2025,4,1),date(2025,9,1),last]
for terminal,printed in [(12700,'10.594687'),(10795,'-6.212551')]:
    flows = [-10000,-2000,500,terminal]
    events = list(zip(dates,flows,strict=True))
    target = solve(flows,[D(x)/365 for x in [0,90,243,365]])
    r = m[10].xirr_bisection(events)
    check(10,f'XIRR {terminal}',r,target)
    check(10,f'printed XIRR {terminal}',f'{target*100:.6f}',printed,True)
    residual = m[10].xnpv(r,events)
    if not abs(residual)<1e-7:
        raise ArithmeticError(residual)
    results.append(('13.10',f'XNPV residual {terminal}',residual,0,'abs < 1e-7'))
    target = solve(flows,[D(x) for x in range(4)])
    for i,fn in [(10,m[10].irr_bisection),(14,m[14].irr),(15,m[15].irr)]:
        check(i,f'equal intervals {terminal}',fn(flows),target)
    if terminal==12700:
        check(10,'periodic IRR printed',f'{target*100:.6f}','3.466088',True)
        check(10,'annualized IRR printed',f'{((1+target)**3-1)*100:.6f}','10.762842',True)
counts = Counter(r[0] for r in results)
for row in rows:
    if row['section'] in counts:
        row.update(benchmarks=counts[row['section']], math_finance='selected investment return checks only',
                   sources='retrieved, see returns_sources.tsv')
with (a.q/'returns_checks.csv').open('w', newline='') as out:
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['section', 'case', 'observed', 'reference', 'comparison'])
    writer.writerows(results)
with tracker.open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
print(len(results), sum(int(r['benchmarks'] or 0) for r in rows), Counter(r['strict'] for r in rows))
