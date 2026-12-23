"""Run from Book 1 root after loans_review.py. Execute only trusted manuscript code."""
import csv
import math
import sys
import types
from collections import Counter
from decimal import Decimal as D, getcontext
from decimal import ROUND_HALF_UP
from pathlib import Path

import audit as a

getcontext().prec = 80
tracker = a.q / 'sections.csv'
rows = list(csv.DictReader(tracker.open()))
modules = {}
results = []
for row in rows:
    if row['section'].startswith('11.'):
        i = int(row['section'][3:])
        p = Path(row['path'])
        if a.blob(p) != row['blob']:
            raise RuntimeError(p)
        mod = types.ModuleType(f'loans{i}')
        sys.modules[mod.__name__] = mod
        exec(compile(a.blocks(p.read_text())[-1], str(p), 'exec'), mod.__dict__)
        modules[i] = mod

m = modules


def check(i, label, actual, expected, exact=False):
    ok = actual == expected if exact else math.isclose(
        actual, float(expected), rel_tol=2e-12, abs_tol=2e-12)
    if not ok:
        raise ValueError(i, label, actual, expected)
    results.append((f'11.{i}', label, actual, expected, 'exact' if exact else 'close'))


def factor(r, n):
    return sum((1+r)**(-t) for t in range(1, n+1))


def ledger(loan, r, n, extra=0, once=None):
    pmt = loan/factor(r, n)
    b = loan
    entries = []
    for t in range(1, n+1):
        interest = b*r
        due = b+interest
        paid = min(due, pmt+(extra if once in (None, t) else 0)) if t<n else due
        b = due-paid
        entries.append((interest, paid-interest, b))
        if not b:
            break
    return entries


def cents(x):
    return x.quantize(D('.01'), rounding=ROUND_HALF_UP)


for rate, n in [(0, 12), (.005, 1), (.005, 24), (.005, 360), (1e-14, 36), (.03125, 8)]:
    loan, r = D(10000), D(str(rate))
    a0 = loan/factor(r, n)
    tag = f'r={r} n={n}'
    values = ledger(loan, r, n)
    for i in range(1, 15):
        if i == 8:
            continue
        func = getattr(m[i], {7:'level_payment', 12:'stable_payment'}.get(i,'payment'))
        check(i, tag+' payment', func(10000, rate, n), a0)
    check(1, tag+' first principal', m[1].first_period(10000, rate, n)['principal'], values[0][1])
    for i, func in [(2, m[2].interest_total), (3, m[3].total_interest)]:
        check(i, tag+' interest', func(10000, rate, n), sum(v[0] for v in values))
    check(4, tag+' balloon', m[4].payment_with_balloon(10000, rate, n, 2500),
          (loan-2500/(1+r)**n)/factor(r,n))
    source = m[5].amortization(10000, rate, n)
    other = m[7].exact_schedule(10000, rate, n)
    for k in sorted({1, max(1,n//2), n}):
        label = tag+f' k={k}'
        interest, principal, balance = values[k-1]
        for i, fn in [(1,m[1].balance), (3,m[3].balance), (6,m[6].prospective_balance),
                      (6,m[6].retrospective_balance), (10,m[10].balance),
                      (13,m[13].remaining_balance), (14,m[14].balance)]:
            check(i, label+' '+fn.__name__, fn(10000, rate, n, k), balance)
        for i, dataset in [(5,source), (7,other)]:
            check(i, label+' principal', dataset[k-1]['principal'], principal)
            check(i, label+' interest', dataset[k-1]['interest'], interest)
    for i, fn in [(7,m[7].rounded_schedule), (12,m[12].cents_schedule)]:
        data = fn(10000,rate,n)
        b = loan
        for t, row in enumerate(data,1):
            interest = cents(b*r)
            paid = b+interest if t==n else min(b+interest,cents(a0))
            b += interest-paid
            if (row['interest'], row['payment'], row['closing']) != (interest,paid,b):
                raise ValueError(i,tag,t)
        check(i, tag+' cent rows reconciled', len(data), n, True)
        check(i, tag+' final', data[-1]['closing'], D(0), True)

r = D('.005')
for i in [11,14]:
    for rate in [0., .005]:
        irr = m[i].periodic_irr(10000, rate, 24, 200)
        check(i, f'proceeds at cost rate for note {rate}',
              10000*factor(D(str(irr)),24)/factor(D(str(rate)),24),9800)
        check(i, f'EAR {rate}', m[i].annual_rates(rate)[1], (1+D(str(rate)))**12-1)
check(8, 'half year', m[8].mortgage_payment(600,0,.5), 100)
check(8, 'monthly P&I', m[8].mortgage_payment(240000,.06,30), 240000/factor(r,360))
check(8, 'housing', m[8].monthly_housing_cost(m[8].mortgage_payment(240000,.06,30),3600,1200),
      240000/factor(r,360)+400)
check(8, 'LTV', m[8].loan_to_value(240000,300000), .8)

totals = []
for extra in [0,200]:
    values = ledger(D(240000),r,360,extra)
    total = sum(v[0] for v in values)
    totals.append(total)
    for i, fn in [(9,m[9].simulate), (13,m[13].schedule), (14,m[14].schedule)]:
        data = fn(240000,.005,360,extra)
        check(i, f'periods extra={extra}', len(data), len(values), True)
        check(i, f'interest extra={extra}', math.fsum(v[2] if i==14 else v['interest'] for v in data), total)
        if i==13:
            check(i, 'audit '+str(extra), m[i].audit(data,240000), True, True)
        if i==14:
            check(i, 'reconciles '+str(extra), m[i].reconciles(data,240000), True, True)

old = 200000/factor(r,240)
new_rate = D('.00375')
new = 200000/factor(new_rate,240)
for i, fn, key in [(10,m[10].refinancing,'monthly_savings'), (13,m[13].refinance,'monthly_saving')]:
    result = fn(200000,.005,240,.00375,240,3000)
    check(i,'refinance savings',result[key],old-new)
for h in (0,12,36,60,240):
    cost = D(3000)
    for t, (interest, principal, balance) in enumerate(ledger(D(200000),new_rate,240)[:h],1):
        cost += (interest+principal)/D('1.003')**t
    cost += (balance if h else D(200000))/D('1.003')**h
    check(10, f'PV horizon {h}', m[10].discounted_cost(200000,.00375,240,h,.003,3000),cost)

text = next(Path('chapter-11').glob('11.14-*')).read_text()
base = sum(v[0] for v in ledger(D(10000),r,24))
one_time = [base-sum(v[0] for v in ledger(D(10000),r,24,500,k)) for k in [2,20]]
for x in [*one_time,*totals,totals[0]-totals[1],old,new,old-new,240000/factor(r,360)]:
    token = f'${cents(x):,.2f}'
    check(14, 'printed '+token, token in text, True, True)
counts = Counter(r[0] for r in results)
for row in rows:
    if row['section'] in counts:
        row.update(benchmarks=counts[row['section']], math_finance='selected loan checks only',
                   sources='retrieved, see loans_sources.tsv')
with (a.q/'loans_checks.csv').open('w', newline='') as out:
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['section', 'case', 'observed', 'reference', 'comparison'])
    writer.writerows(results)
with tracker.open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
print(len(results), sum(int(r['benchmarks'] or 0) for r in rows), Counter(r['strict'] for r in rows))
