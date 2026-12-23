"""Run from Book 1 root after streams_review.py. Execute only trusted manuscript code."""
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
    if row['section'].startswith('10.'):
        i = int(row['section'][3:])
        p = Path(row['path'])
        if a.blob(p) != row['blob']:
            raise RuntimeError(p)
        mod = types.ModuleType(f'streams{i}')
        sys.modules[mod.__name__] = mod
        exec(compile(a.blocks(p.read_text())[0], str(p), 'exec'), mod.__dict__)
        modules[i] = mod

m = modules


def check(i, label, actual, expected, exact=False):
    ok = actual == expected if exact else math.isclose(
        actual, float(expected), rel_tol=2e-10, abs_tol=2e-10)
    if not ok:
        raise ValueError(i, label, actual, expected)
    results.append((f'10.{i}', label, actual, expected, 'exact' if exact else 'close'))


origin = date(2024, 1, 1)
end = origin + timedelta(days=365)
offset = [(0, -100), (1, 10**16), (1, -10**16 + 110)]
dated = [(origin + timedelta(days=365*t), x) for t, x in offset]
project = [m[14].CashFlow(*v) for v in offset]
check(1, 'offset', m[1].value_at([m[1].CashFlow(*v) for v in offset], .1), 0)
check(2, 'offset', m[2].npv([m[2].CashFlow(*v) for v in dated], origin, .1), 0)
check(10, 'offset', m[10].pv(offset, .1), 0)
check(11, 'offset', m[11].xnpv(.1, dated), 0)
check(14, 'offset', m[14].irr(project), .1)
check(15, 'offset', m[15].bisect_irr(offset, 0, 1), .1)
for lo, hi, expected in [(.05, .15, .1), (.15, .3, .2)]:
    # -100x² + 230x - 132 = -100(x-1.1)(x-1.2), x = 1 + IRR.
    amounts = [-100, 230, -132]
    label = f'IRR {lo} to {hi}'
    check(13, label, m[13].irr_bisect(amounts, lo, hi), expected)
    check(14, label, m[14].irr([m[14].CashFlow(t, v) for t, v in enumerate(amounts)], lo, hi), expected)
    check(15, label, m[15].bisect_irr(list(enumerate(amounts)), lo, hi), expected)

for r in [-.125, 0., .03125, .125]:
    d = D(str(r))
    u = 1+d
    for days in (0, 182, 365, 366):
        day = origin + timedelta(days=days)
        label = f'{days} days r={r}'
        for basis in (360, 365):
            convention = 'ACT/365F' if basis == 365 else 'ACT/360'
            check(2, label+' '+convention, m[2].npv([m[2].CashFlow(day, 100)], origin, r, convention),
                  100/u**(D(days)/basis))
        check(11, label, m[11].xnpv(r, [(day, 100)], origin), 100/u**(D(days)/365))
    if r > 0:
        check(8, f'perpetuity {r}', m[8].perpetuity_pv(100, r), 100/d)
        check(8, f'due {r}', m[8].perpetuity_due_pv(100, r), 100/d*u)
        check(8, f'deferred {r}', m[8].deferred_perpetuity_pv(100, r, 3), 100/d/u**3)
    for n in (1, 2, 12, 48):
        tag = f'r={r} n={n}'
        pairs = [(t, 100) for t in range(1, n+1)]
        pv = sum(100/u**t for t, _ in pairs)
        fv = sum(100*u**(n-t) for t, _ in pairs)
        check(1, tag, m[1].value_at([m[1].CashFlow(*v) for v in pairs], r), pv)
        check(3, tag, m[3].pv_level_ordinary(100, r, n), pv)
        check(3, tag+' FV', m[3].fv_level_ordinary(100, r, n), fv)
        check(4, tag, m[4].pv(100, r, n), pv)
        check(4, tag+' FV', m[4].fv(100, r, n), fv)
        check(4, tag+' payment', m[4].payment_from_pv(float(pv), r, n), 100)
        check(5, tag, m[5].due_pv(100, r, n), pv*u)
        check(5, tag+' FV', m[5].due_fv(100, r, n), fv*u)
        check(6, tag, m[6].deferred_pv(100, r, n, 3), pv/u**3)
        if r > 0:
            check(8, tag, m[8].finite_annuity_pv(100, r, n), pv)
        check(10, tag, m[10].pv(pairs, r), pv)
        check(10, tag+' FV', m[10].fv(pairs, r, n), fv)
        check(12, tag, m[12].npv(r, [-500]+[100]*n), pv-500)
        check(12, tag+' PI', m[12].profitability_index(r, [-500]+[100]*n), pv/500)
        check(14, tag, m[14].value_at(m[14].ordinary(100, n), r), pv)
        check(15, tag, m[15].annuity(100, n, r), pv)
        for g in [r, r-1e-8, .02, -.2]:
            growth = D(str(g))
            label = tag+f' g={g}'
            gp = sum(100*(1+growth)**(t-1)/u**t for t, _ in pairs)
            check(7, label, m[7].pv(100, r, g, n), gp)
            check(7, label+' FV', m[7].fv(100, r, g, n), gp*u**n)
            check(14, label, m[14].value_at(m[14].growing(100, g, n), r), gp)
            check(15, label, m[15].growing(100, g, n, r), gp)
            if g < r:
                check(9, label, m[9].finite_pv(100, r, g, n), gp)
                if n == 1:
                    spread = D.from_float(r)-D.from_float(g)
                    check(9, label+' infinite', m[9].pv(100, r, g), 100/spread)
                    check(9, label+' deferred', m[9].deferred_pv(100, r, g, 3), 100/spread/u**3)
counts = Counter(r[0] for r in results)
for row in rows:
    if row['section'] in counts:
        row.update(benchmarks=counts[row['section']], math_finance='selected cash flow checks only',
                   sources='retrieved, see streams_sources.tsv')
with (a.q/'streams_checks.csv').open('w', newline='') as out:
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['section', 'case', 'observed', 'reference', 'comparison'])
    writer.writerows(results)
with tracker.open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
print(len(results), sum(int(r['benchmarks'] or 0) for r in rows), Counter(r['strict'] for r in rows))
