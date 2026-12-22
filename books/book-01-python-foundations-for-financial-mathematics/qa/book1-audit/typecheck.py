"""Check each extracted suite in a separate import root. Run after audit.py."""
import audit as a
from pathlib import Path
import concurrent.futures, tempfile, csv, threading, re
q=a.q
rows=list(csv.DictReader((q/'sections.csv').open()))
def strict(row):
    if row['test_status']=='pending':return ''
    path=Path(row['path'])
    s=path.read_text()
    ch,n=map(int,row['section'].split('-')[0].split('.'))
    files=a.files_for(ch,n,'solutions' in row['section'],s,a.blocks(s))
    with tempfile.TemporaryDirectory() as td:
        wd=Path(td)
        for name,body in files.items():
            p=wd/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(body)
        rc,out=a.run(['-m','mypy','--strict','--cache-dir',str(cache/str(threading.get_ident())),'.'],wd,150)
        row['strict']='pass' if rc==0 else 'inspect'
        return '### '+row['section']+' exit='+str(rc)+'\n'+out+'\n'
with tempfile.TemporaryDirectory() as td:
    cache=Path(td)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        with (q/'isolated.log').open('w') as f:
            for out in pool.map(strict,rows):
                f.write(out);f.flush()
with (q/'sections.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

