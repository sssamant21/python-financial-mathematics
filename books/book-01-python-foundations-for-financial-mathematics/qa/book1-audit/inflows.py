"""Supplement the phase 1 tracker after labs.py, recheck.py and package.py."""
import csv, json, re, subprocess, types
from pathlib import Path
import audit as a
from package import assemble
q=a.q
log=(q/'package.log').read_text()
counts={10:8,11:9,12:8,13:12}
for n,count in counts.items():
    for mode in ['runtime','strict']:
        if f'5.{n} {mode} exit=0' not in log:raise ValueError((n,mode))
    if f'Ran {count} tests in' not in log.split(f'5.{n} runtime exit=0')[1].split('\nOK')[0]:raise ValueError(n)
def cents(x):
    whole,remainder=divmod(x,100)
    return whole+int(remainder>50 or (remainder==50 and whole%2==1))
def amount(x,scale):
    return f'{x//10**scale}.{x%10**scale:0{scale}d}'
cases=[[100050,200050],[0],[10**10]*1000,[50,100],[49],[51],[150],[250]]
cases.extend([[i,10000] for i in range(200)])
with (q/'inflows.csv').open('w') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['section','count','sum_in_1e-4_USD','expected','actual'])
    for n,key in [(11,'research.py'),(12,'src/financial_inflows/core.py')]:
        m=types.ModuleType('inflow')
        exec(assemble(n)[key],m.__dict__)
        config=assemble(12)['fixtures/settings.json'].encode()
        for case in cases:
            data=json.dumps([dict(id=str(i),currency='USD',amount=amount(x,4)) for i,x in enumerate(case)]).encode()
            got=m.analyze(data,config)
            expected=amount(cents(sum(case)),2)
            if got['total']!=expected or got['count']!=len(case):raise ArithmeticError(got)
            w.writerow([f'5.{n}',len(case),sum(case),expected,got['total']])
if sum(map(cents,cases[0]))!=3000 or cents(sum(cases[0]))!=3001:raise ArithmeticError()
rows=list(csv.DictReader((q/'sections.csv').open()))
for row in rows:
    s=row['section']
    if s not in ('5.10','5.11','5.12','5.13','5.13-solutions'):continue
    p=Path(row['path'])
    r=subprocess.run(['pandoc','-f','gfm+tex_math_dollars','-t','html5','--mathjax',str(p)],capture_output=True,text=True,check=True)
    if r.stderr or '<h1' not in r.stdout:raise ValueError(p)
    row.update(blob=a.blob(p),explanation='selected contracts reviewed',sources='selected official references checked')
    if s!='5.13':
        n=int(s.split('-')[0].split('.')[1])
        row.update(strict='pass',diagnostics='see package.log',test_status='pass',tests_run=counts[n])
    else:
        row.update(strict='no code',test_status='see companion',explanation='20 prompts matched to answers')
    if s in ('5.11','5.12'):
        row.update(math_finance='integer sum and half-even checks',benchmarks=len(cases))
    if s.startswith('5.13'):row.update(math_finance='rounding and precision only')
with (q/'sections.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
from collections import Counter
print(Counter(r['strict'] for r in rows),Counter(r['test_status'] for r in rows))
