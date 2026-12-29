"""Run from Book 1 root after tvm_review.py. Execute only trusted manuscript code."""
import csv
import math
import re
import sys
import types
from collections import Counter
from decimal import Decimal as D, getcontext
from fractions import Fraction
from pathlib import Path

import audit as a

getcontext().prec = 80
tracker = a.q / 'sections.csv'
rows = list(csv.DictReader(tracker.open()))
modules = {}
results = []
for row in rows:
    if row['section'].startswith('9.'):
        i = int(row['section'][2:])
        p = Path(row['path'])
        if a.blob(p) != row['blob']:
            raise RuntimeError(p)
        mod = types.ModuleType(f'tvm{i}')
        sys.modules[mod.__name__] = mod
        exec(compile(a.blocks(p.read_text())[0], str(p), 'exec'), mod.__dict__)
        modules[i] = mod

m = modules


def check(i, label, actual, expected, exact=False):
    ok = actual == expected if exact else math.isclose(
        actual, float(expected), rel_tol=2e-12, abs_tol=1e-11)
    if not ok:
        raise ValueError(i, label, actual, expected)
    results.append((f'9.{i}', label, actual, expected, 'exact' if exact else 'close'))


for t, amount in enumerate([-1000, 75, 0, 1080]):
    check(2, f'year {t}', m[2].timeline(m[2].fixture(), horizon=3, currency='USD')[1][t], amount, True)
for name, x, y in zip(['interest', 'balance'], m[3].simple_interest(2400., .06, 1.5), [216, 2616], strict=True):
    check(3, name, x, y)
check(3, '90/360', m[3].year_fraction(90, 360), .25)
rates = [-.125, 0., .03125, .125]
for r, n in [(r, n) for r in rates for n in [1, 2, 12, 48]] + [(1e-17, 10**16)]:
    f = (1 + D(str(r))) ** n
    tag = f'{r} for {n} periods'
    check(1, tag, m[1].accumulation(r, n), f)
    for future in [True, False]:
        check(1, f'{tag} future={future}', m[1].equivalent(1000., r, n, to_future=future), 1000*f if future else 1000/f)
    check(4, tag, m[4].compound_amount(1000., r, n), 1000*f)
    check(5, tag, m[5].present_value(1000., r, n), 1000/f)
    check(6, tag, m[6].future_value(1000., r, n), 1000*f)
    check(7, tag, m[7].discount_factor(r, n), 1/f)
    for i in (8, 9):
        flows = [m[i].Flow('x', n, 1000.)]
        check(i, tag, m[i].value_flows(flows, r)[1], 1000/f)
    check(9, tag+' NPV', m[9].net_present_value(500., flows, r)[1], 1000/f-500)

for r in rates:
    d = D(str(r))
    for k in (1, 2, 12):
        e = (1+d/k)**k-1
        tag = f'j={r} m={k}'
        check(10, tag, m[10].nominal_to_effective(r, k), e)
        check(10, tag+' inverse', m[10].effective_to_nominal(float(e), k), d)
        check(11, tag, m[11].effective_annual(r, k), e)
        check(11, tag+' inverse', m[11].nominal_for_effective(float(e), k), d)
        check(12, tag, m[12].continuous_from_nominal(r, k), (1+e).ln())
        c = m[16].Convention(r, k)
        for t in (1, 3, 15):
            label = f'{tag} t={t}'
            fv = 1000*(1+e)**t
            b = float(fv)
            check(11, label, m[11].future_value(1000., r, k, t), fv)
            if k == 1:
                check(12, label+' continuous FV', m[12].future_value(1000., r, t), 1000*(d*t).exp())
                check(12, label+' continuous PV', m[12].present_value(1000., r, t), 1000*(-d*t).exp())
            check(13, label, m[13].nominal_annual(1000., b, t, k), d)
            check(15, label, m[15].future_value(1000., r, t, k), fv)
            check(16, label, m[16].future_value(1000., c, t), fv)
            check(15, label+' rate', m[15].solve_nominal_rate(1000., b, t, k), d)
            check(16, label+' rate', m[16].solve_rate(1000., b, t, k), d)
            if r:
                check(14, label, m[14].nominal_years(1000., b, r, k), t)
                check(15, label+' time', m[15].solve_years(1000., b, r, k), t)
                check(16, label+' time', m[16].solve_time(1000., b, c), t)
            events = [(0, -500), (t, 1000)]
            pv = 1000/(1+e)**t-500
            check(15, label+' NPV', m[15].net_present_value(events, r, k), pv)
            check(16, label+' NPV', m[16].report(events, c)['npv'], pv)

zero = m[16].Convention(0)
check(16, 'identity', m[16].future_value(1000, zero, 0), 1000, True)
check(16, 'cancellation', m[16].report([(0, 1e16), (0, 1), (0, -1e16+2)], zero)['npv'], 3, True)
for i in (13, 14, 16):
    try:
        if i == 16:
            m[i].parse_cashflow_csv('year,amount\n0,"100')
        else:
            m[i].finite(Fraction(1, 10**400), 'input')
    except ValueError:
        check(i, 'open quote' if i == 16 else 'underflow', 'rejected', 'rejected', True)
    else:
        raise RuntimeError(i)

events = [(0, -1000), (1, 400), (2, 500), (3, 300)]
npv = sum(D(x)/(1+D('.08')/12)**(12*t) for t, x in events)
check(17, 'project', m[17].npv(events, .08, 12), npv)
p = next(Path("chapter-09").glob("9.17-*"))
answers = [s.split('**Answer and method:** ')[1].replace(',', '') for s in p.read_text().splitlines()
           if s.startswith('**Answer and method:** ')]
if len(answers) != 20:
    raise RuntimeError('expected 20 answers')
u = D('1.1')
for j, value, places in [
    (1, 5500/D('1.08'), 4), (1, 5500/D('1.08')-5000, 4),
    (3, 2500*(1+D('.06')*3), 0), (4, 2500*D('1.06')**3, 2),
    (5, 8000/D('1.05')**4, 2), (6, 3000*D('1.04')**5, 2),
    (7, D('1.07')**-3, 8), (8, 100/u+200/u**2, 4),
    (9, -1000+600/u+600/u**2, 4), (10, 100*(D('1.01')**12-1), 6),
    (11, 1000*D('1.06'), 0), (11, 1000*D('1.005')**12, 4),
    (12, 1500*D('.10').exp(), 4), (13, 100*((D(4840)/4000).sqrt()-1), 0),
    (14, D(2).ln()/D('1.08').ln(), 5), (15, 100*u.ln(), 6),
    (15, 1200*(u**(D(1)/12)-1), 4), (16, D(2000), 0),
    (17, 1000*D('.95')**2, 2), (18, D(0), 0), (20, npv, 4)
]:
    token = f'{value:.{places}f}'
    check(17, f'answer {j} includes {token}', bool(re.search(r'(?<![0-9.])'+re.escape(token)+r'(?![0-9])', answers[j-1])), True, True)
for j, token in [(2, '(0-2000) (1900) (31400)'), (19, 'yearamount; rows 0-1000; 1400; 2800')]:
    check(17, f'event transcription {j}', token in answers[j-1], True, True)
counts = Counter(r[0] for r in results)
for row in rows:
    if row['section'] in counts:
        row.update(benchmarks=counts[row['section']], math_finance='selected TVM checks only',
                   sources='retrieved, see tvm_sources.tsv')
with (a.q/'tvm_checks.csv').open('w', newline='') as out:
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['section', 'case', 'observed', 'reference', 'comparison'])
    writer.writerows(results)
with tracker.open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
print(len(results), sum(int(r['benchmarks'] or 0) for r in rows), Counter(r['strict'] for r in rows))
