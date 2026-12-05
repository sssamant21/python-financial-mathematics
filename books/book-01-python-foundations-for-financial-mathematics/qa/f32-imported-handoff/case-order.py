from pathlib import Path
import csv, tempfile, subprocess,sys
d=Path(__file__).parent
with (d/'dated-payments.csv').open() as f:
    rows=list(csv.DictReader(f))
want={'combined [100, 0] [354, 358] -0.965','split [100, 0] [354, 358] -0.965','delayed [40, 60] [414, 358] -0.359'}
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'rows.csv'
    for case in ('reordered','unknown','misassigned'):
        items=[dict(r) for r in reversed(rows)]
        if case=='unknown': items[0]['case']='Delayed'
        if case=='misassigned': items[0]['case']='split'
        with p.open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=['cents','case','month'])
            w.writeheader();w.writerows(items)
        r=subprocess.run([sys.executable,d/'dated-adapter.py',p],capture_output=True,text=True)
        ok=(r.returncode==0 and set(r.stdout.splitlines())==want) if case=='reordered' else (r.returncode!=0 and not r.stdout and 'invalid dated payment case' in r.stderr)
        print(case,'PASS' if ok else 'FAIL',flush=True)
        assert ok
