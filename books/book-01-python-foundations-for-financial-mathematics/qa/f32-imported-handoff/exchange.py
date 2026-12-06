"""Exercise the batch CLI before it can project any dated CSV."""
import csv,json,subprocess,tempfile
from pathlib import Path
d=Path(__file__).parent
with (d/'identified-payments.csv').open() as f: rows=list(csv.reader(f))[1:]
base=dict(batch='batch-A',revision=1,rows=rows)
failed=False
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'input.json'
    for rev in (1,2):
        if rev==2:
            rows[1][-1],rows[3][-1]='40','60'
        for mask in range(4):
            data=[x[:] for x in rows]
            for bit,amount in enumerate(('40','60')):
                a,b=[x for x in data if x[-1]==amount]
                if mask & (1<<bit):
                    a[0],b[0]=b[0],a[0]
            p.write_text(json.dumps(dict(base,revision=rev,rows=data)))
            r=subprocess.run(['node',d/'batch-revision.mjs',f'batch-A/{rev}',p],capture_output=True)
            if mask:
                assert r.returncode and not r.stdout and b'wrong event' in r.stderr
            else:
                assert not r.returncode and list(csv.reader(r.stdout.decode().splitlines()))[1:]==[x[1:] for x in rows]
print('2 controls, 6 exchanges passed')
