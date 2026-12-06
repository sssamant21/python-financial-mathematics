"""Exercise the batch CLI before it can project any dated CSV."""
import csv,json,subprocess,tempfile
from pathlib import Path
d=Path(__file__).parent
with (d/'identified-payments.csv').open() as f: rows=list(csv.reader(f))[1:]
base=dict(batch='batch-A',revision=1,rows=rows)
failed=False
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'input.json'
    for token in ['1','1.0000000000000001','0.99999999999999999','1.0','1e0','0','-1']:
        p.write_text(json.dumps(base).replace('"revision": 1','"revision": '+token))
        r=subprocess.run(['node',d/'batch-revision.mjs','batch-A/1',p],capture_output=True)
        ok=(r.returncode==0 and bool(r.stdout)) if token=='1' else (r.returncode!=0 and not r.stdout and b'invalid batch envelope' in r.stderr)
        print(token,'PASS' if ok else 'FAIL',r.returncode,len(r.stdout))
        failed |= not ok
raise SystemExit(int(failed))
