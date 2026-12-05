"""Project a verified envelope into a dated CSV and execute the existing reader."""
from pathlib import Path
import csv,json,subprocess,sys,tempfile
d=Path(__file__).parent
with (d/'identified-payments.csv').open() as f:
    old=list(csv.reader(f))[1:]
new=[[i,c,m,{'S1':'40','S2':'60'}.get(i,n)] for i,c,m,n in old]
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'batch.json'
    for batch,rev,rows,reason in [('batch-A',2,new[::-1],None),('batch-A',1,old,'wrong batch/revision'),('batch-B',2,new,'wrong batch/revision'),('batch-A',2,old,'wrong event')]:
        p.write_text(json.dumps(dict(batch=batch,revision=rev,rows=rows)))
        r=subprocess.run(['node',d/'batch-revision.mjs','batch-A/2',p],capture_output=True,text=True)
        if reason:
            assert r.returncode!=0 and not r.stdout and reason in r.stderr
            print(reason,'no CSV emitted; valuation skipped')
            continue
        r.check_returncode()
        path=Path(tmp)/'dated.csv';path.write_text(r.stdout)
        output=subprocess.check_output([sys.executable,d/'dated-adapter.py',path],text=True)
        assert set(output.splitlines())=={'combined [100, 0] [354, 358] -0.965','split [100, 0] [354, 358] -0.965','delayed [40, 60] [414, 358] -0.359'}
        print(output,end='')
