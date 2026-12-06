"""Exercise the batch CLI before it can project any dated CSV."""
import csv,json,subprocess,tempfile
from pathlib import Path
d=Path(__file__).parent
with (d/'identified-payments.csv').open() as f: rows=list(csv.reader(f))[1:]
base=dict(batch='batch-A',revision=1,rows=rows)
failed=False
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'input.json'
    for i in range(5):
        for j in range(5):
            if i==j: continue
            copy=[row[:] for row in rows]
            copy[i][0]=rows[j][0]  # preserve every projected field
            for data in (copy,copy[::-1]):
                p.write_text(json.dumps(dict(base,rows=data)))
                r=subprocess.run(['node',d/'batch-revision.mjs','batch-A/1',p],capture_output=True)
                assert r.returncode and not r.stdout and b'wrong event' in r.stderr,(i,j)
print('40 duplicate substitutions blocked')
