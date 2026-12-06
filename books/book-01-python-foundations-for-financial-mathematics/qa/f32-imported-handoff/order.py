"""Project a verified envelope into a dated CSV and execute the existing reader."""
from pathlib import Path
import csv,json,subprocess,sys,tempfile
d=Path(__file__).parent
with (d/'identified-payments.csv').open() as f:
    old=list(csv.reader(f))[1:]
new=[[i,c,m,{'S1':'40','S2':'60'}.get(i,n)] for i,c,m,n in old]
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'batch.json'
    for rev,events in enumerate((old,new),1):
        for i in range(5):
            rows=events[i:]+events[:i]
            batch='batch-A'
            reason=None
            p.write_text(json.dumps(dict(batch=batch,revision=rev,rows=rows)))
            r=subprocess.run(['node',d/'batch-revision.mjs',f'batch-A/{rev}',p],capture_output=True,text=True)
            r.check_returncode()
            path=Path(tmp)/'dated.csv';path.write_text(r.stdout)
            output=subprocess.check_output([sys.executable,d/'dated-adapter.py',path],text=True)
            assert set(output.splitlines())=={'combined [100, 0] [354, 358] -0.965','split [100, 0] [354, 358] -0.965','delayed [40, 60] [414, 358] -0.359'}
            assert len(output.splitlines())==3
print("10 rotations passed")
