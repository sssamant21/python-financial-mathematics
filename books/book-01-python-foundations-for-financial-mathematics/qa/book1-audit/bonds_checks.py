"""Run from Book 1 root after bonds_review.py. Execute only trusted manuscript code."""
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
    if row['section'].startswith('12.'):
        i = int(row['section'][3:])
        p = Path(row['path'])
        if a.blob(p) != row['blob']:
            raise RuntimeError(p)
        mod = types.ModuleType(f'bonds{i}')
        sys.modules[mod.__name__] = mod
        exec(compile(a.blocks(p.read_text())[0], str(p), 'exec'), mod.__dict__)
        modules[i] = mod

m = modules


def check(i, label, actual, expected, exact=False):
    ok = actual == expected if exact else math.isclose(
        actual, float(expected), rel_tol=2e-12, abs_tol=2e-12)
    if not ok:
        raise ValueError(i, label, actual, expected)
    results.append((f'12.{i}', label, actual, expected, 'exact' if exact else 'close'))


def price(F, c, n, y, k):
    return sum((F*c/k + (F if j == n else 0))/(1+y/k)**j for j in range(1,n+1))


def risk(F, c, n, y, k):
    # Estimate derivatives from PV alone, with 80-digit arithmetic.
    h = D('1e-15')
    p = price(F,c,n,y,k)
    up = price(F,c,n,y+h,k)
    down = price(F,c,n,y-h,k)
    slope = (up-down)/(2*h)
    curvature = (up+down-2*p)/h**2
    return p, -slope*(1+y/k)/p, -slope/p, curvature/p, -slope/10000


for k, years in [(1,1), (2,3), (4,5)]:
    n = k*years
    for c in [0.,.06]:
        for y in [-.01,0.,.04,.06,.09]:
            args = (1000,c,n,y,k)
            tag = f'm={k} n={n} c={c} y={y} '
            terms = (D(1000),D(str(c)),n,D(str(y)),k)
            ref = risk(*terms)
            p,mac,mod,conv,dv = ref
            if y >= 0:
                check(1,tag+'PV',m[1].price(1000,c,years,y,k),p)
                schedule = m[2].schedule(1000,c,years,k)
                check(2,tag+'PV',m[2].price(schedule,y,k),p)
                check(3,tag+'PV',m[3].price(1000,c,years,y,k),p)
                check(3,tag+'annuity',m[3].annuity_price(1000,c,years,y,k),p)
            if not c:
                check(4,tag+'zero',m[4].price(1000,y,years,k),p)
                check(4,tag+'yield',m[4].implied_yield(1000,float(p),years,k),y)
                check(4,tag+'duration',m[4].modified_duration(y,years,k),mod)
                check(4,tag+'convexity',m[4].convexity(y,years,k),conv)
            flows = m[5].cash_flows(1000,c,n,k)
            check(5,tag+'flat',m[5].flat_price(flows,y,k),p)
            check(5,tag+'curve',m[5].curve_price(flows,[(1+y/k)**-j for j in range(1,n+1)]),p)
            check(6,tag+'YTM',m[6].ytm(1000,c,n,float(p),k),y)
            check(6,tag+'price',m[6].price(*args),p)
            for i, fn in [(7,m[7].metrics),(9,m[9].analytics),(10,m[10].bond),
                          (11,m[11].analytics),(12,m[12].bond)]:
                result = fn(*args)
                for field,expected in [('price',p),('modified_duration',mod),('macaulay_duration',mac),
                                       ('modified',mod),('macaulay',mac),('duration',mod),
                                       ('convexity',conv),('dv01',dv)]:
                    if field in result:
                        check(i,tag+field,result[field],expected)
            bond = m[16].Bond(1000,c,n,k)
            check(16,tag+'YTM',m[16].solve_ytm(bond,float(p)),y)
            annual = float((1+D(str(y))/k)**k-1)
            check(16,tag+'spot',m[16].spot_price(bond,{j/k:annual for j in range(1,n+1)}),p)
            values = m[16].analytics(bond,y)
            for key,v,z in zip(['price','macaulay','modified','convexity','dv01'],m[17].metrics(*args),ref,strict=True):
                check(16,tag+key,values[key],z)
                check(17,tag+key,v,z)

for year in (2024,2026):
    start, end = date(year,1,1),date(year,7,1)
    days = 182 if year==2024 else 181
    for d in (0,40,90,days-1):
        tag = f'{year} elapsed={d}'
        ai = m[8].accrued(1000,.06,2,start,end,start+timedelta(days=d))
        est = D(30)*d/days
        check(8,tag+' accrued',ai,est)
        check(8,tag+' full',m[8].dirty(980,ai),980+est)
        check(8,tag+' clean',m[8].clean(float(980+est),ai),980)

nodes = [(1,.03),(2,.035),(3,.04),(5,.045)]
for t in [1,1.5,2,2.5,3,4,5]:
    spot = D('.025')+D('.005')*D(t) if t<=3 else D('.04')+D('.0025')*(t-3)
    check(13,f'spot {t}',m[13].interpolate(nodes,t),spot)
    check(13,f'df {t}',m[13].discount_factor(nodes,t),(1+spot)**(-D(t)))
for r in [-.01,0.,.035]:
    for mode in ['annual','periodic','continuous']:
        def discount(t, rate):
            if mode=='continuous':
                return (-rate*t).exp()
            k = 2 if mode=='periodic' else 1
            return (1+rate/k)**(-k*t)
        first = discount(1,D('.03'))
        last = discount(3,D(str(r)))
        growth = first/last
        fwd = {'annual':growth.sqrt()-1,'periodic':2*(growth.sqrt().sqrt()-1),
               'continuous':growth.ln()/2}[mode]
        tag = f'{mode} r={r}'
        check(14,tag+' DF',m[14].df_from_spot(r,3,mode),last)
        check(14,tag+' spot',m[14].spot_from_df(float(last),3,mode),r)
        check(15,tag+' ratio',m[15].forward_from_dfs(float(first),float(last),1,3,mode),fwd)
        check(15,tag+' spots',m[15].forward_from_spots(.03,r,1,3,mode),fwd)
        check(15,tag+' rebuild',m[15].forward_df(float(first),float(fwd),1,3,mode),last)
        if mode=='annual':
            check(14,tag+' forward',m[14].implied_forward(float(first),float(last),1,3),fwd)
            check(17,tag+' forward',m[17].forward(float(first),float(last),1,3),fwd)
            check(13,tag+' forward',m[13].forward([(1,.03),(3,r)],1,3),fwd)

positions = [(1000,.06,6,.06,2),(2000,.04,10,.05,2),(1500,0.,8,.045,2)]
bonds = [(m[16].Bond(F,c,n,k),y) for F,c,n,y,k in positions]
for bp in [-50,50,100,200]:
    dy = D(bp)/10000
    totals = [D(0)]*3
    for F,c,n,y,k in positions:
        terms = D(F),D(str(c)),n,D(str(y)),k
        p,_,mod,conv,_ = risk(*terms)
        exact = price(D(F),D(str(c)),n,D(str(y))+dy,k)-p
        linear = -mod*p*dy
        for i,value in enumerate([exact,linear,linear+conv*p*dy**2/2]):
            totals[i] += value
        if bp==100 and F==2000:
            check(17,'printed B loss',round(exact,2),D('-83.08'),True)
    results12 = m[12].portfolio(positions,bp)
    results16 = m[16].portfolio_scenario(bonds,bp)
    results17 = m[17].portfolio_shock(positions,bp)
    for i,key in enumerate(['exact','duration','second_order']):
        label = f'{bp} bp {key}'
        check(12,label,results12[key],totals[i])
        check(16,label,results16[key if i<2 else 'duration_convexity'],totals[i])
        check(17,label,results17[i],totals[i])
        if bp==100:
            check(17,label+' printed',round(totals[i],2),D(['-157.77','-161.46','-157.71'][i]),True)
def previous(section):
    row = next(r for r in rows if r['section']==section)
    path = Path(row['path'])
    if a.blob(path) != row['blob']:
        raise RuntimeError(path)
    module = types.ModuleType('prior'+section)
    exec(compile(a.blocks(path.read_text())[0],str(path),'exec'),module.__dict__)
    return module


annuities = previous('10.4')
irr = previous('10.13')
loans = previous('11.4')
for k in (1,2,4):
    n = 3*k
    payment = loans.payment_with_balloon(1000,.06/k,n,1000)
    check(5,f'11.4 balloon installment m={k}',payment,60/k)
    for y in (.04,.06,.08):
        quote = m[5].annuity_price(1000,.06,n,y,k)
        pv = annuities.pv(payment,y/k,n)+1000/(1+y/k)**n
        check(5,f'10.4 coupon PV plus redemption m={k} y={y}',quote,pv)
        periodic = irr.irr_bisect([-quote]+[payment]*(n-1)+[1000+payment],tol=1e-14)
        check(6,f'10.13 annualized IRR m={k} y={y}',m[6].ytm(1000,.06,n,quote,k),k*periodic)

counts = Counter(r[0] for r in results)
for row in rows:
    if row['section'] in counts:
        row.update(benchmarks=counts[row['section']], math_finance='selected fixed income checks only',
                   sources='retrieved, see bonds_sources.tsv')
with (a.q/'bonds_checks.csv').open('w', newline='') as out:
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['section', 'case', 'observed', 'reference', 'comparison'])
    writer.writerows(results)
with tracker.open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
print(len(results), sum(int(r['benchmarks'] or 0) for r in rows), Counter(r['strict'] for r in rows))
