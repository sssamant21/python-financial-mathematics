"""Exercise the batch CLI before it can project any dated CSV."""
import csv,json,subprocess,tempfile
from pathlib import Path
d=Path(__file__).parent
with (d/'identified-payments.csv').open() as f: rows=list(csv.reader(f))[1:]
base=dict(batch='batch-A',revision=1,rows=rows)
failed=False
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'input.json'
    for name,obj in [('valid',base),('extra',dict(base,rev=2)),('missing',dict(batch='batch-A',rows=rows)),
                     ('batch array',dict(base,batch=['batch-A'])),('revision string',dict(base,revision='1')),
                     ('revision array',dict(base,revision=[1])),('fraction',dict(base,revision=1.5)),
                     ('rows object',dict(base,rows={})),('short row',dict(base,rows=[rows[0][:3]]))]:
        p.write_text(json.dumps(obj))
        r=subprocess.run(['node',d/'batch-revision.mjs','batch-A/1',p],text=True,capture_output=True)
        ok=(r.returncode==0 and len(r.stdout.splitlines())==6) if name=='valid' else (r.returncode!=0 and not r.stdout and 'invalid batch envelope' in r.stderr)
        print(name,'PASS' if ok else 'FAIL','exit',r.returncode)
        failed|=not ok
raise SystemExit(failed)
