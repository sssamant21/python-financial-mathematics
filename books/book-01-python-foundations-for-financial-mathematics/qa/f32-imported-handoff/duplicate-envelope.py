"""Literal wire fixtures: JSON dicts cannot represent duplicate members."""
import csv,json,subprocess,tempfile
from pathlib import Path
d=Path(__file__).parent
with (d/'identified-payments.csv').open() as f: rows=list(csv.reader(f))[1:]
body=json.dumps(dict(batch='batch-A',revision=1,rows=rows))
failed=False
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'input.json'
    for prefix in ['','"batch":"batch-A",','"revision":2,',r'"rev\u0069sion":1,','"rows":[],']:
        p.write_text('{'+prefix+body[1:])
        r=subprocess.run(['node',d/'batch-revision.mjs','batch-A/1',p],capture_output=True,text=True)
        ok=(r.returncode!=0 and 'duplicate envelope field' in r.stderr and not r.stdout) if prefix else (r.returncode==0 and len(r.stdout.splitlines())==6)
        print(prefix or 'control','PASS' if ok else 'FAIL','exit',r.returncode)
        failed|=not ok
raise SystemExit(failed)
