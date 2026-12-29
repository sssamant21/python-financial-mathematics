"""Reconcile successful output against the manuscript tracker before recording coverage."""
import csv, hashlib, json, platform, re, sys
from pathlib import Path
from collections import Counter
from importlib.metadata import version
import audit as a
from regress_book1 import jobs

if not __debug__:
    raise RuntimeError('Assertions required')
scopes={
    '1.1': 'Three-period compound growth',
    '1.2': 'Negative rates and zero periods',
    '1.3': 'Positive geometric growth',
    '1.4': 'Weighted return in decimal units',
    '1.5': 'Array cash-flow total and calculator smoke test',
    '1.6': 'Half-cent output formatting',
    '1.7': 'Unrounded tax and signed cash flows',
    '1.8': 'Sequential returns and portfolio weights',
    '1.9': 'Percentage loss at two principal scales',
    '1.10': 'Negative growth, invalid term and nonfinite input',
    '1.11': 'Monthly interest before rounding',
    '1.12': 'Semiannual compounding through the calculator',
    '1.13': 'Simple-interest expression and account balance from fixtures',
    '1.13-solutions': 'Discounting, signed percentage change and nonfinite input',
    '2.1': 'Reject nonfinite account balances',
    '2.2': 'Reconciliation at and beyond one cent',
    '2.3': 'Band selection for the sample return',
    '2.4': 'Holding-period return with preceding example inputs',
    '2.5': 'Separate signed totals',
    '2.6': 'Stop at the correct compounding period',
    '2.7': 'Ending balance from the period ledger',
    '2.8': 'Discounted receipts against direct present values',
    '2.9': 'Consecutive month labels',
    '2.10': 'Final partial payment and payoff month',
    '2.11': 'Parse a text rate',
    '2.12': 'Scenario counts and conservation, plus six report regressions',
    '2.13': 'Evaluate the printed predicate for missing, invalid, nonfinite and zero values',
    '2.13-solutions': 'Finiteness checks and business versus internal rounding',
    '3.1': 'Two-period discounting with reciprocal rounding',
    '3.2': 'Negative zero and infinity',
    '3.3': 'Signed net cash flow',
    '3.4': 'Time zero versus missing target',
    '3.5': 'Contribution timing',
    '3.6': 'Independent closure state',
    '3.7': 'Boolean period rejection',
    '3.8': 'Documented function and negative growth',
    '3.9': 'Zero-period identity',
    '3.10': 'Nominal to periodic rate conversion',
    '3.11': 'Composed present value with two periods',
    '3.12': 'Caller precision preservation',
    '3.15': 'Twenty prompts mapped to answers, with separate executable companion',
    '4.14': 'Aliasing, quantity totals and 20 answer mappings including seven table entries',
    '5.6': 'Isolated pip arguments plus offline workflow',
    '5.7': 'Environment path validation plus offline workflow',
    '5.8': 'Local-only binary installs and hash enforcement plus offline workflow',
}
root=Path(sys.argv[1]).resolve()
q=a.q
def read(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))
def save(name, data):
    with (q/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(data)
def folder(n):
    return root/str(n)/'qa/book1-audit'
def log(n,file):
    return (folder(n)/file).read_text()
def runs(s):
    return [int(x) for x in re.findall(r'^Ran (\d+) tests?\b',s,re.M)]
results=json.loads((root/'results.json').read_text())
assert results=={str(k):dict.fromkeys(names.split(),0) for k,names in jobs.items()}
rows=read(q/'sections.csv')
assert len(rows)==330 and len({r['section'] for r in rows})==330
assert all(r['release']=='hold' and a.blob(Path(r['path']))==r['blob'] for r in rows)
baseline = {r['section']:r for r in rows}
for k, names in jobs.items():
    for name in names.split():
        assert (q/(name+'.py')).read_bytes()==(folder(k)/(name+'.py')).read_bytes(),name
    staged = read(folder(k)/'sections.csv')
    assert len(staged)==330 and {r['section'] for r in staged}==baseline.keys()
    for row in staged:
        for field in ('blob','path','strict','tests_run'):
            assert row[field]==baseline[row['section']][field], (k,row['section'],field)
        assert row['blob']==a.blob(root/str(k)/row['path'])
b=Counter()
def count(n,name):
    b.update(r['section'] for r in read(folder(n)/(name+'.csv')))
for name in ('foundation_checks','input_checks','ch01_checks','ch02_checks','ch03_checks'):
    count(1,name)
count(5,'inflows')
count(6,'numpy_checks')
observed={1:0,2:0}
assert runs(log(1,'ch03_suites.log'))[-1]==31
assert len(re.findall(r'^test_.*[(]chapter03_solutions[.].* [.][.][.] ok$',log(1,'ch03_suites.log'),re.M))==7
observed[3]=31
observed[4]=sum(runs((root/'4/ch04_suites.txt').read_text()))
observed[5]=sum(runs((root/'5/ch05_modules.txt').read_text())+runs(log(5,'package.log')))
observed[6]=sum(runs((root/'6/ch06_suites.txt').read_text()))
for i,name in enumerate('pandas charts tvm streams loans bonds returns probability stats portfolio numerics simulation financial_data testing capstone'.split(),7):
    count(i,('chart' if i==8 else name)+'_checks')
    observed[i]=sum(runs(log(i,name+'.log')))
assert runs(log(21,'capstone_wheel.log'))==[171,171]
assert runs((root/'1/test_ch02_report.txt').read_text())==[6]
assert len(read(folder(21)/'benchmarks.csv'))==254
blocks=read(folder(1)/'foundation_blocks.csv')
assert len(blocks)==641 and sum(x['runtime']=='exit 0' for x in blocks)==636
assert Counter(r['runtime'].split(':')[0] for r in blocks)=={'exit 0':636,'TypeError':3,'NameError':1,'ZeroDivisionError':1}
assert {r['section'] for r in blocks if r['strict']!='pass'}=={r['section'] for r in rows if r['strict']=='expected diagnostics'}
mismatches=[(r['section'],b[r['section']],r['benchmarks']) for r in rows if b[r['section']]!=int(r['benchmarks'] or 0)]
assert not mismatches,mismatches
assert sum(b.values())==7038
newlog=(root/'1/test_foundation_coverage.txt').read_text()
assert runs(newlog)==[45] and newlog.strip().endswith('OK')
passed=set(re.findall(r'^(test_\w+) .* \.\.\. ok$',newlog,re.M))
queue=read(q/'unit_coverage_queue.csv')
assert len(queue)==len(passed)==45
mapping={r['section']:r for r in queue}
summaries=[]
for i in range(1,22):
    chapter=[r for r in rows if r['section'].startswith(str(i)+'.')]
    assert observed[i]==sum(int(r['tests_run']) for r in chapter),(i,observed[i])
    summaries.append(dict(chapter=i,entries=len(chapter),python_blocks=sum(int(r['python_fences']) for r in chapter),
        suite_executions=observed[i],benchmarks=sum(b[r['section']] for r in chapter),
        new_checks=sum(r['section'] in mapping for r in chapter),
        strict_pass=sum(r['strict']=='pass' for r in chapter),
        expected_diagnostics=sum(r['strict']=='expected diagnostics' for r in chapter),
        no_code=sum(r['strict']=='no code' for r in chapter)))
assert baseline['17.14']['tests_run']=='13'
assert 'test_multiple_roots_by_bracket' in log(17,'numerics.log')
assert sum(observed.values())==3049
for r in rows:
    key=r['section']
    if key not in mapping:
        assert r['test_status']!='pending'
        continue
    item=mapping[key]
    assert r['blob']==item['blob'] and r['path']==item['path']
    method='test_'+key.replace('.','_').replace('-','_')
    passed.remove(method)
    status='see companion' if key=='3.15' else 'external pass'
    assert r['test_status'] in ('pending',status)
    item['test_status']=r['test_status']=status
    item['review action']='Verified numbering and 7 companion tests' if key=='3.15' else 'Executed selected listing contract'
    item['test_method']=method
    item['result']='pass'
    item['scope']=scopes[key]
assert not passed
save('regression_by_chapter.csv',summaries)
save('unit_coverage_queue.csv',queue)
save('sections.csv',rows)
(q/'foundation_coverage.log').write_text(newlog)
env={p:version(p) for p in ('mypy','numpy','pandas','scipy','matplotlib','openpyxl','pandas-stubs','types-openpyxl','scipy-stubs')}
detail=dict(python=platform.python_version(),system=platform.system(),versions=env,script_exits=results,
    statuses=Counter(r['test_status'] for r in rows),suite_executions=sum(observed.values()),benchmarks=sum(b.values()),
    new_checks=len(queue),additional_cross_chapter=254,installed_capstone=[171,171],
    foundation_outcomes=Counter(r['runtime'] for r in blocks),foundation_context=Counter(r['setup'] for r in blocks),
    scripts={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(q.glob('*.py')) if p.stem in set(' '.join(jobs.values()).split())|{'audit','regress_book1','verify_regression','input_boundary'}})
(q/'regression_results.json').write_text(json.dumps(detail,indent=2)+'\n')
print(detail['statuses'],len(queue),sum(map(len,results.values())))
