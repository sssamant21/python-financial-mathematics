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
        for a,b in [(60,40),(40,60),(60,60),(40,40)]:
            rows[1][-1],rows[3][-1]=str(a),str(b)
            p.write_text(json.dumps(dict(base,revision=rev,rows=rows[::-1])))
            r=subprocess.run(['node',d/'batch-revision.mjs',f'batch-A/{rev}',p],capture_output=True)
            valid=(a,b)=={1:(60,40),2:(40,60)}[rev]
            if valid:
                assert r.returncode==0 and list(csv.reader(r.stdout.decode().splitlines()))[1:]==[x[1:] for x in rows[::-1]]
            else:
                assert r.returncode and not r.stdout and b'wrong event' in r.stderr
            print(rev,a,b,'accepted' if valid else 'blocked')
