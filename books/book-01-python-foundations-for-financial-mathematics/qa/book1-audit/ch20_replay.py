"""Verify trusted Chapter 20 listings with optimized Python and deliberate faults."""
import csv, json, platform, re, subprocess, sys, tempfile
from pathlib import Path
import audit as a

results = []
for row in csv.DictReader((a.q/'sections.csv').open()):
    key = row['section']
    if not key.startswith('20.'):
        continue
    path = Path(row['path'])
    if a.blob(path) != row['blob']:
        raise ValueError(path)
    blocks = a.blocks(path.read_text())
    with tempfile.TemporaryDirectory() as td:
        names = [f'block{i}.py' for i in range(len(blocks))]
        commands = [[name] for name in names]
        if key == '20.15':
            names = ['finlib/__init__.py','finlib/valuation.py','demo.py','tests/test_valuation.py']
            commands = [['demo.py'],['-m','unittest','discover','-s','tests','-v']]
        for name, code in zip(names,blocks,strict=True):
            file = Path(td)/name
            file.parent.mkdir(exist_ok=True)
            file.write_bytes(code.encode())
        counts = []
        for cmd in commands:
            r = subprocess.run([sys.executable,'-O',*cmd],cwd=td,capture_output=True,text=True,timeout=60,check=True)
            counts.extend(int(n) for n in re.findall(r'Ran (\d+) tests?',r.stderr))
        if sum(counts) != int(row['tests_run']):
            raise AssertionError((key,counts))
        results.append(dict(section=key,blocks=len(names),optimized_tests=sum(counts),commands=commands))

faults = []
for i,old,new,reason in [
    (13,'Mapping, Set, str','Set, str','accept mapping keys'),
    (13,' or exports_buffer( cashflows )','', 'accept direct buffer'),
    (13,'islice(iterator, 1001)','islice(iterator, 1000)','truncate excess input'),
    (13,'len(flows) > 1000','len(flows) >= 1000','reject upper bound'),
    (13,'hashlib.sha256(raw)','hashlib.sha256(raw[::-1])','hash wrong bytes'),
    (13,'enumerate(values)','enumerate(sorted(values))','sort before valuation'),
    (14,'payment / (1.0 + rate)','payment * (1.0 + rate)','compound payment'),
    (16,'payment / (1.0 + rate)','payment / (1.0 + rate) ** 2','extra period')
]:
    src = max(a.code(20,i),key=len)
    if reason=='accept direct buffer':
        old = ' or exports_buffer(\n        cashflows\n    )'
    if src.count(old)!=1:
        raise ValueError(old)
    with tempfile.TemporaryDirectory() as td:
        (Path(td)/'trial.py').write_text(src.replace(old,new))
        r = subprocess.run([sys.executable,'trial.py'],cwd=td,capture_output=True,text=True,timeout=60)
        failed = re.findall(r'^FAIL: (test_\w+)',r.stderr,re.M)
        if reason == 'reject upper bound' and 'ValueError: cash-flow count exceeds' in r.stderr:
            failed += re.findall(r'^ERROR: (test_limit_and_read_ahead)',r.stderr,re.M)
        if r.returncode!=1 or not failed:
            raise AssertionError((reason,r.stderr[-300:]))
        faults.append(dict(section=f'20.{i}',fault=reason,failed_tests=failed))
print(len(results),sum(x['optimized_tests'] for x in results),len(faults))
(a.q/'ch20_replay.json').write_text(json.dumps(dict(python=platform.python_version(),runs=results,faults=faults),indent=2)+'\n')
